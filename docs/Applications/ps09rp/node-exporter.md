---
title: Node Exporter
description: Prometheus node metrics exporter on ps09rp
icon: simple/prometheus
---

<h1 align="center">Node Exporter</h1>

<figure markdown="span">
  ![Node Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Prometheus Node Exporter on ps09rp.</figcaption>
</figure>

</br>

## Notes

Node Exporter exposes hardware and OS metrics from the `ps09rp` Raspberry Pi 4 node for ingestion by Prometheus.

## Service Configuration

- **Host**: `ps09rp`
- **Compose Location**: `infrastructure/hosts/ps09rp/node-exporter`
- **Container**: `node-exporter`
    - **Image**: `quay.io/prometheus/node-exporter:v1.12.1`
    - **Port**: `9100/tcp`
    - **PID Namespace**: `host`
    - **Volumes**: `/:/rootfs:ro`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `quay.io/prometheus/node-exporter`
- **Upstream Repository**: [prometheus/node_exporter](https://github.com/prometheus/node_exporter)
