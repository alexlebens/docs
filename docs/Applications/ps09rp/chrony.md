---
title: Chrony
description: Secondary NTP/NTS time server with Let's Encrypt certificates on ps09rp
icon: material/wrench-clock
---

<h1 align="center">Chrony</h1>

<figure markdown="span">
  ![Chrony](/images/logos/chrony.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Chrony](/images/logos/chrony-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }  
  <figcaption>Chrony NTP/NTS time server on ps09rp.</figcaption>
</figure>

</br>

## Notes

Chrony on `ps09rp` serves as the secondary local NTP and NTS time server, synchronizing with upstream time servers and maintaining local hardware clock alignment.

## Service Configuration

- **Host**: `ps09rp`
- **Compose Location**: `infrastructure/hosts/ps09rp/chrony`
- **Containers**:
    - `chrony`:
        - **Image**: `dockurr/chrony:4.6.1`
        - **Ports**: `123/udp`, `4460/tcp`
        - **Security**: NTS enabled, sysclk synchronization
    - `chrony-certbot`:
        - **Image**: `certbot/dns-cloudflare:v5.8.0`
        - **Domain**: `ps09rp.alexlebens.dev`
        - **Function**: Manages and auto-renews Cloudflare DNS-validated TLS certificates for NTS

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dockurr/chrony`
- **Upstream Repository**: [dockur/chrony](https://github.com/dockur/chrony)
