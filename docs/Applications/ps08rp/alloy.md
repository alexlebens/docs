---
title: Alloy
description: Grafana Alloy telemetry agent on ps08rp
icon: simple/grafana
---

<h1 align="center">Alloy</h1>

<figure markdown="span">
  ![Alloy](/images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Grafana Alloy agent running on ps08rp.</figcaption>
</figure>

</br>

## Notes

Grafana Alloy acts as the unified telemetry and metrics collector on the Raspberry Pi node `ps08rp`. It gathers Docker container logs, system telemetry, and transmits them to Loki and Prometheus backends in the cluster.

## Service Configuration

- **Host**: `ps08rp`
- **Compose Location**: `infrastructure/hosts/ps08rp/alloy`
- **Container**: `alloy`
    - **Image**: `grafana/alloy:v1.19.2`
    - **Port**: `12345/tcp`
    - **Volumes**:
        - `./config.alloy:/etc/alloy/config.alloy:ro`
        - `/var/run/docker.sock:/var/run/docker.sock:ro`
        - `alloy-data:/var/lib/alloy/data`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `grafana/alloy`
- **Upstream Repository**: [grafana/alloy](https://github.com/grafana/alloy)
