---
title: Blackbox Exporter
description: Prometheus blackbox probing agent on ps10rp
icon: simple/prometheus
---

<h1 align="center">Blackbox Exporter</h1>

<figure markdown="span">
  ![Blackbox Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Prometheus Blackbox Exporter on ps10rp.</figcaption>
</figure>

</br>

## Notes

The Prometheus Blackbox Exporter on `ps10rp` performs active health and latency checks on local services and external upstream connections.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/blackbox-exporter`
- **Container**: `blackbox-exporter`
    - **Image**: `quay.io/prometheus/blackbox-exporter:v0.28.0`
    - **Port**: `9115/tcp`
    - **Volumes**: `./blackbox.yml:/etc/blackbox_exporter/config.yml:ro`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `quay.io/prometheus/blackbox-exporter`
- **Upstream Repository**: [prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter)
