---
title: Node Exporter
description: Prometheus node metrics exporter on ps02sn
icon: simple/prometheus
---

<h1 align="center">Node Exporter</h1>

<figure markdown="span">
  ![Node Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Prometheus Node Exporter on ps02sn.</figcaption>
</figure>

</br>

## Notes

Prometheus Node Exporter exposes kernel, filesystem, memory, CPU, and hardware performance metrics for Unix systems.

Running on `ps02sn` with host PID sharing and rootfs mounting to allow the central Prometheus server to scrape Synology DSM system metrics.

## Service Configuration

- **Host**: `ps02sn`
- **Compose Location**: `infrastructure/hosts/ps02sn/node-exporter`
- **Container**: `node-exporter`
    - **Image**: `quay.io/prometheus/node-exporter:v1.13.1`
    - **Port**: `9100/tcp`
    - **PID Namespace**: `host`
    - **Volumes**:
        - `/:/rootfs:ro`: Host root filesystem for disk and hardware stat collection
        - `/volume1/docker/node-exporter/textfile:/textfile:ro`: Textfile collector directory for custom metrics
    - **Command**:
        - `--path.rootfs=/rootfs`
        - `--collector.textfile.directory=/textfile`

## Folder Size Metrics

Directory sizes on `ps02sn` are collected via the textfile collector without adding a separate exporter container.

- **Script**: `infrastructure/hosts/ps02sn/node-exporter/collect-folder-sizes.sh`
- **Tracked Directories**:
    - Top-level: `/volume1/Data`, `/volume1/docker`, `/volume1/Share`, `/volume1/Storage`, `/volume1/TimeMachine` (`/volume1/Garage` is excluded since Garage exports its own storage metrics natively)
    - Immediate subfolders of `/volume1/Share` and `/volume1/Storage` (collected in a single `du -d 1` pass per parent)
- **Low-I/O Execution**: Runs `du -B 1 --exclude='#snapshot'` under `ionice -c 3 nice -n 19` (idle I/O priority, falling back to `nice -n 19` if `ionice` is unavailable) with a lock directory to prevent overlapping runs and atomic file writes.
- **Schedule (DSM Task Scheduler)**: Daily at `01:00` (off-peak) as user `root`, running:
    ```bash
    /volume1/docker/infrastructure/hosts/ps02sn/node-exporter/collect-folder-sizes.sh
    ```
- **Exposed Metrics**:
    - `node_directory_size_bytes{path, name, parent, depth}`
    - `node_directory_size_scan_duration_seconds{target}`
    - `node_directory_size_last_run_timestamp_seconds`
- **Dashboard**: Visualized in the **Folder Usage** section of the `Synology` Grafana dashboard (provisioned by [Synology SNMP](../cl01tl/synology-snmp.md)).

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `quay.io/prometheus/node-exporter`
- **Upstream Repository**: [prometheus/node_exporter](https://github.com/prometheus/node_exporter)
