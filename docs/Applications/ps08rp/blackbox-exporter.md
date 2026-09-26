---
title: Blackbox Exporter
description: Prometheus blackbox probing agent on ps08rp
icon: simple/prometheus
---

<h1 align="center">Blackbox Exporter</h1>

<figure markdown="span">
  ![Blackbox Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Prometheus Blackbox Exporter on ps08rp.</figcaption>
</figure>

</br>

## Notes

The Prometheus Blackbox Exporter allows blackbox probing of network endpoints over HTTP, HTTPS, DNS, TCP, and ICMP.

On `ps08rp`, it tests network latency, external DNS resolution, and local gateway availability from outside the main Kubernetes cluster overlay network.

## Service Configuration

- **Host**: `ps08rp`
- **Compose Location**: `infrastructure/hosts/ps08rp/blackbox-exporter`
- **Container**: `blackbox-exporter`
    - **Image**: `quay.io/prometheus/blackbox-exporter:v0.28.0`
    - **Port**: `9115/tcp`
    - **Volumes**:
        - `./blackbox.yml:/etc/blackbox_exporter/config.yml:ro`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `quay.io/prometheus/blackbox-exporter`
- **Upstream Repository**: [prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter)
