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
    - **Image**: `quay.io/prometheus/node-exporter:v1.12.1`
    - **Port**: `9100/tcp`
    - **PID Namespace**: `host`
    - **Volumes**:
        - `/:/rootfs:ro`: Host root filesystem for disk and hardware stat collection
    - **Command**: `--path.rootfs=/rootfs`

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `quay.io/prometheus/node-exporter`
- **Upstream Repository**: [prometheus/node_exporter](https://github.com/prometheus/node_exporter)
