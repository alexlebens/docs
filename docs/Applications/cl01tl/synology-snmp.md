---
title: Synology SNMP
description: >-
    Prometheus SNMP exporter for Synology NAS disk, volume, and temperature metrics.
icon: material/harddisk
---

<h1 align="center">Synology Snmp</h1>

<figure markdown="span">
  ![Synology SNMP](/images/logos/prometheus.webp){ width="300" .no-image-shadow }
  <figcaption>Prometheus SNMP exporter for Synology NAS disk, volume, and temperature metrics.</figcaption>
</figure>

</br>

## Notes

Synology SNMP runs the Prometheus `snmp_exporter` and scrapes the Synology NAS (`ps02sn`) over SNMPv3 (SHA authentication, no privacy) using the built-in `synology` module. Prometheus scrapes it through a `ScrapeConfig` every minute.

### Key Features

- **Per-Disk Metrics:** Temperature, status, health status, remaining life, bad sectors, retries, and SMART attributes keyed by `diskID`.
- **Per-Volume Metrics:** RAID/volume status, total size, and free size keyed by `raidName`, plus volume and storage IO.
- **System Metrics:** System temperature, fan status, CPU, and memory utilization.
- **Dashboard:** The `Synology` Grafana dashboard (folder `hardware`) is provisioned from the chart and also includes a **Folder Usage** section backed by `ps02sn`'s `node-exporter` textfile collector ([Node Exporter](../ps02sn/node-exporter.md)).

### Credentials

SNMPv3 credentials are read from OpenBao at `/ps02sn/snmp/config` (properties `username`, `password`). An `ExternalSecret` renders them into the exporter `auth.yml`.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `5m` CPU / `30Mi` Memory          |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v0.31.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/synology-snmp)
- **App Sources:**
    - [github.com/prometheus/snmp_exporter](https://github.com/prometheus/snmp_exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
