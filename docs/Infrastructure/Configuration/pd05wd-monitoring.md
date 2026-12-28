---
title: Desktop Host Monitoring (pd05wd)
description: Lightweight hardware telemetry, CPU/GPU thermals, Windows Event Logs, and Prometheus/Loki integration for pd05wd
icon: simple/grafana
---

<h1 align="center">Desktop Host Monitoring (pd05wd)</h1>

<figure markdown="span">
  ![Grafana](/images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Lightweight hardware telemetry, thermal monitoring, and log streaming for pd05wd.</figcaption>
</figure>

</br>

## Overview

`pd05wd` is a dedicated Windows workstation equipped with an NVIDIA GPU for compute workloads (such as llama-server and Stable Diffusion WebUI Forge) alongside development environments in WSL 2.

Monitoring a Windows workstation running WSL 2 poses a specific architectural challenge:

- **The WSL 2 Virtualization Barrier:** WSL 2 runs inside a lightweight Hyper-V utility VM. Standard Linux tools (`lm-sensors`, `/proc/cpuinfo`, `sysfs`, `node_exporter`) inside WSL 2 cannot access physical motherboard sensor chips (LPC/Super I/O, ACPI thermal zones, or CPU MSRs).
- **Resource Efficiency:** The monitoring stack must maintain an imperceptible memory and CPU footprint (< 80 MB total RAM, ~0% idle CPU) while providing real-time CPU package thermals, GPU core/hotspot temperatures, fan RPMs, Windows OS metrics, and Windows Event Logs.

To achieve this, lightweight native exporters run on the Windows host and stream telemetry into the primary Kubernetes cluster ([`cl01tl`](../../Applications/cl01tl/kube-prometheus-stack.md)) via **Prometheus** and **Loki**.

---

## Architecture

```mermaid
flowchart TD
    subgraph Host["pd05wd (Windows Host)"]
        direction TB
        LHM["LibreHardwareMonitor\n(Kernel Driver / WMI Provider)\nCPU & GPU DTS, Fans"]
        WE["windows_exporter (:9182)\n(OS Counters + WMI Bridge)\n~20 MB RAM"]
        Alloy["Grafana Alloy (:12345)\n(Windows Event Log Source)\n~40 MB RAM"]

        LHM -->|WMI Sensors| WE
    end

    subgraph Cluster["cl01tl (Kubernetes Cluster)"]
        Prom["Prometheus\n(kube-prometheus-stack)\nScrapeConfig (:9182)"]
        Loki["Loki Gateway\nhttps://loki.alexlebens.dev\n(:443 /push)"]
        Grafana["Grafana Dashboards\nNode & Hardware Telemetry"]
    end

    WE -->|Scraped by HTTP / Tailscale| Prom
    Alloy -->|Push Event Logs via HTTPS| Loki
    Prom --> Grafana
    Loki --> Grafana
```

---

## Component Stack

| Component                  | Responsibility                                                   | Memory Footprint | Collection Mechanism                                      |
| -------------------------- | ---------------------------------------------------------------- | ---------------- | --------------------------------------------------------- |
| **`windows_exporter`**     | OS metrics (CPU %, RAM, Disks, Network, System)                  | ~15–25 MB RAM    | Windows Performance Counters & WMI                        |
| **`LibreHardwareMonitor`** | Physical CPU package/core temps, GPU die/hotspot temps, fan RPMs | ~20–30 MB RAM    | Low-level ring-0 kernel driver exposing WMI               |
| **`Grafana Alloy`**        | Windows Event Log collection & log shipping                      | ~35–50 MB RAM    | Native Windows Event Log API (`loki.source.windowsevent`) |

---

## Installation & Configuration

### 1. Configure LibreHardwareMonitor (Hardware Thermals)

Windows does not expose granular per-core or GPU hotspot thermals through standard Windows Performance Counters. LibreHardwareMonitor bridges this gap via WMI:

1. Download the latest release of [LibreHardwareMonitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases).
2. Extract the archive to `C:\Program Files\LibreHardwareMonitor\`.
3. Open `LibreHardwareMonitor.exe` as Administrator.
4. Under the **Options** menu, enable:
    - **Run on Windows Startup**
    - **Start Minimized** / **Minimize to System Tray**
    - **WMI** &rarr; **WMI Provider Enabled**

When the WMI provider is active, sensor readings are published under the `root\LibreHardwareMonitor` namespace, which `windows_exporter` queries directly.

---

### 2. Install `windows_exporter`

Install `windows_exporter` as a native Windows service with the `openhardwaremonitor` and `thermalzone` collectors enabled:

Open PowerShell as Administrator:

```powershell
msiexec /i https://github.com/prometheus-community/windows_exporter/releases/latest/download/windows_exporter-amd64.msi `
  ENABLED_COLLECTORS="cpu,cs,logical_disk,memory,net,os,system,thermalzone,openhardwaremonitor" `
  LISTEN_PORT="9182"
```

Verify the endpoint is serving metrics:

```powershell
curl http://127.0.0.1:9182/metrics
```

---

### 3. Install & Configure Grafana Alloy

Grafana Alloy runs as a native Windows background service to ingest and ship Windows Event Logs (System, Application, Security) directly to Loki.

#### A. Install Alloy

In PowerShell as Administrator:

```powershell
winget install Grafana.Alloy
```

#### B. Configure `config.alloy`

Save the following configuration to `C:\Program Files\Grafana\Alloy\config.alloy`:

```alloy
logging {
  level  = "info"
  format = "logfmt"
}

// -------------------------------------------------------------
// Windows Event Logs -> cl01tl Loki
// -------------------------------------------------------------
loki.source.windowsevent "application_and_system" {
  locale_as_events = true
  event_log_name   = "Application,System"
  xpath_query      = "*[System[(Level=1 or Level=2 or Level=3)]]" // Critical, Error, Warning
  forward_to       = [loki.process.filter.receiver]
  labels           = {
    host = "pd05wd",
    job  = "windows-eventlog",
  }
}

loki.process "filter" {
  forward_to = [loki.write.cluster_loki.receiver]

  stage.drop {
    older_than          = "1h"
    drop_counter_reason = "too old"
  }
}

loki.write "cluster_loki" {
  endpoint {
    url = "https://loki.alexlebens.dev/loki/api/v1/push"
  }
}
```

#### C. Restart the Service

```powershell
Restart-Service alloy
Get-Service alloy
```

---

## Cluster Ingestion (`cl01tl`)

### Prometheus ScrapeConfig

In `infrastructure/clusters/cl01tl/helm/kube-prometheus-stack/templates/scrape-config.yaml`, a `ScrapeConfig` targets `pd05wd` on port `9182`:

```yaml
apiVersion: monitoring.coreos.com/v1alpha1
kind: ScrapeConfig
metadata:
  name: external-windows-desktop-http
  namespace: {{ .Release.Namespace }}
  labels:
    app.kubernetes.io/name: external-windows-desktop-http
    {{- include "custom.labels" . | nindent 4 }}
spec:
  staticConfigs:
    - labels:
        job: windows-exporter
        host: pd05wd
      targets:
        - pd05wd{{ include "custom.domain" . }}:9182
  metricsPath: /metrics
  scheme: HTTP
```

### Grafana Dashboard

A dedicated Windows host dashboard (`windows.json`) is packaged with `kube-prometheus-stack` under the `hardware` category, providing:

- Overall host status, uptime, CPU%, RAM%, and primary GPU temperature gauges.
- GPU telemetry & thermals: GPU core temperatures, throttle warning limits, main fan RPM, dedicated/total VRAM usage, and power draw (% TDP).
- CPU utilization breakdown (idle, user mode, privileged/kernel mode, DPC/interrupts).
- Physical memory allocation (used vs available).
- Logical disk partition space (free vs used across volumes like `C:`, `F:`) and disk throughput (read/write Bps).
- Network traffic rates (Rx/Tx Bps).

---

## Key Telemetry Metrics

| Metric                                            | Description                                                  | Source                                      |
| ------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------- |
| `windows_gpu_temperature_celsius`                 | GPU main core temperature sensor reading                     | `windows_exporter` (gpu collector)          |
| `windows_gpu_temperature_warning_celsius`         | GPU thermal throttle threshold temperature                   | `windows_exporter` (gpu collector)          |
| `windows_gpu_fan_speed_rpm`                       | GPU main cooling fan RPM                                     | `windows_exporter` (gpu collector)          |
| `windows_gpu_adapter_memory_dedicated_bytes`      | Dedicated GPU VRAM allocation                                | `windows_exporter` (gpu collector)          |
| `windows_gpu_power_usage_ratio`                   | Current GPU power draw ratio of TDP                          | `windows_exporter` (gpu collector)          |
| `windows_cpu_time_seconds_total`                  | CPU core utilization breakdown (idle, user, privileged, dpc) | `windows_exporter` (cpu collector)          |
| `windows_memory_available_bytes`                  | Available system physical RAM                                | `windows_exporter` (memory collector)       |
| `windows_logical_disk_free_bytes`                 | Logical disk partition free storage                          | `windows_exporter` (logical_disk collector) |
| `windows_net_bytes_received_total` / `sent_total` | Network interface ingress and egress throughput              | `windows_exporter` (net collector)          |
| `{host="pd05wd", job="windows-eventlog"}`         | Critical, Error, and Warning Windows event logs              | Grafana Alloy &rarr; Loki                   |
