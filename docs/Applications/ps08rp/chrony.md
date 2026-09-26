---
title: Chrony
description: Authoritative local NTP/NTS time server with Let's Encrypt certificates on ps08rp
icon: material/wrench-clock
---

<h1 align="center">Chrony</h1>

<figure markdown="span">
  ![Chrony](/images/logos/chrony.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Chrony](/images/logos/chrony-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }  
  <figcaption>Chrony NTP/NTS time server on ps08rp.</figcaption>
</figure>

</br>

## Notes

Chrony provides high-precision time synchronization across all local LAN subnets, servers, and Kubernetes nodes. Running with Network Time Security (NTS) enabled, authenticated via automatically renewed Cloudflare DNS Let's Encrypt certificates.

## Service Configuration

- **Host**: `ps08rp`
- **Compose Location**: `infrastructure/hosts/ps08rp/chrony`
- **Containers**:
    - `chrony`:
        - **Image**: `dockurr/chrony:4.6.1`
        - **Ports**: `123/udp` (NTP), `4460/tcp` (NTS-KE)
        - **Features**: NTS enabled, hardware RTC synchronization (`rtcsync`), step corrections enabled
    - `chrony-certbot`:
        - **Image**: `certbot/dns-cloudflare:v5.8.0`
        - **Domain**: `ps08rp.alexlebens.dev`
        - **Function**: Issues and automatically renews TLS certificates via Cloudflare DNS challenge, copying them directly to Chrony's runtime volume

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dockurr/chrony`
- **Upstream Repository**: [dockur/chrony](https://github.com/dockur/chrony)
