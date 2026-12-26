---
title: NUT Server
description: Network UPS Tools server and Prometheus exporter on ps08rp
icon: material/transit-connection-variant
---

<h1 align="center">NUT Server</h1>

<figure markdown="span">
  ![Eaton UPS](/images/devices/eaton-5PX1500RTG2.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>NUT Server and UPS monitor running on ps08rp.</figcaption>
</figure>

</br>

## Notes

The Network UPS Tools (NUT) server interfaces directly with the Eaton 5PX 1500RT G2 UPS over USB. It serves UPS telemetry and power loss events to the local network, Prometheus, and Tailscale.

For comprehensive architectural details and shutdown behavior, refer to the [Eaton UPS Hardware Guide](../../Hardware/eaton-ups.md).

## Service Configuration

- **Host**: `ps08rp`
- **Compose Location**: `infrastructure/hosts/ps08rp/nut-server`
- **Containers**:
    - `nut-server`:
        - **Image**: `instantlinux/nut-upsd:2.8.5-r1`
        - **Port**: `3493/tcp`
        - **Hardware Access**: `/dev/bus/usb` with `privileged: true`
        - **Driver**: `usbhid-ups` (Vendor ID `0463`)
    - `nut-exporter`:
        - **Image**: `ghcr.io/druggeri/nut_exporter:3.3.0`
        - **Port**: `9199/tcp`
        - **Function**: Scrapes NUT status metrics for Prometheus collection
    - `tailscale-nut`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `nut-ps08rp`
        - **Function**: Allows authenticated tailnet nodes to query UPS state

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `instantlinux/nut-upsd`
- **Upstream Repository**: [networkupstools/nut](https://github.com/networkupstools/nut)
