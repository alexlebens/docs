---
title: Cloudflare DDNS
description: Dynamic DNS updater syncing public IP with Cloudflare on ps10rp
icon: simple/cloudflare
---

<h1 align="center">Cloudflare DDNS</h1>

<figure markdown="span">
  ![Cloudflare DDNS](/images/logos/cloudflare.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Cloudflare Dynamic DNS updater running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Cloudflare DDNS automatically monitors changes to the homelab's public WAN IP and updates DNS A/AAAA records on Cloudflare.

Running on `ps10rp` to keep the apex and edge records (`lebens-home.net`) continuously routed to the local network ingress.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/cloudflare-ddns`
- **Container**: `cloudflare-ddns`
    - **Image**: `favonia/cloudflare-ddns:1.17.1`
    - **Environment**:
        - `DOMAINS=lebens-home.net`
        - `PROXIED=true`
    - **Security**: Rootless, `cap_drop: all`, read-only root filesystem

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `favonia/cloudflare-ddns`
- **Upstream Repository**: [favonia/cloudflare-ddns](https://github.com/favonia/cloudflare-ddns)
