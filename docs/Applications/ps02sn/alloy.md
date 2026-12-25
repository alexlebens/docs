---
title: Alloy
description: Grafana Alloy telemetry agent and syslog collector on ps02sn
icon: simple/grafana
---

<h1 align="center">Alloy</h1>

<figure markdown="span">
  ![Alloy](/images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Grafana Alloy telemetry collector on ps02sn.</figcaption>
</figure>

</br>

## Notes

Grafana Alloy is a vendor-neutral telemetry collector with native support for OpenTelemetry, Prometheus, and Loki pipelines.

On `ps02sn` (Synology RackStation RS2418RP+), Alloy collects Docker container logs, receives system logs via UDP syslog, and forwards observability data to the central cluster monitoring stack.

## Service Configuration

- **Host**: `ps02sn`
- **Compose Location**: `infrastructure/hosts/ps02sn/alloy`
- **Container**: `alloy`
    - **Image**: `grafana/alloy:v1.21.2`
    - **Ports**:
        - `1514/udp`: Syslog receiver
        - `12345/tcp`: Internal HTTP API & metrics
    - **Volumes**:
        - `./config.alloy:/etc/alloy/config.alloy:ro`: Alloy pipeline definition
        - `/var/run/docker.sock:/var/run/docker.sock:ro`: Docker socket for container log scraping
        - `alloy-data:/var/lib/alloy/data`: Local state and WAL storage

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `grafana/alloy`
- **Upstream Repository**: [grafana/alloy](https://github.com/grafana/alloy)
