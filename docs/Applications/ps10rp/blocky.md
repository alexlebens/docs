---
title: Blocky
description: Fast DNS proxy, ad-blocker, and PowerDNS backend on ps10rp
icon: simple/adblock
---

<h1 align="center">Blocky</h1>

<figure markdown="span">
  ![Blocky](/images/logos/blocky.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Blocky and PowerDNS running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Blocky runs on `ps10rp` (PiBox) as an edge DNS proxy and ad-blocker with a PowerDNS backend for authoritative zone management and Tailscale DNS integration.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/blocky`
- **Containers**:
    - `blocky`:
        - **Image**: `ghcr.io/0xerr0r/blocky:v0.35.0`
        - **Ports**: `53/tcp`, `53/udp`, `8081/tcp`
        - **Volumes**: `./config.yml:/app/config.yml`
    - `powerdns`:
        - **Image**: `powerdns/pdns-auth-48:4.8.5`
        - **Port**: `5353/tcp`
        - **Backend**: SQLite database (`/config/pdns.sqlite3`)
    - `tailscale-blocky`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `blocky-ps10rp`

## Schedules & Backups

| Job Type         | Schedule        |
| ---------------- | --------------- |
| Postgres Backups | `0 25 15 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/0xerr0r/blocky`
- **Upstream Repository**: [0xERR0R/blocky](https://github.com/0xERR0R/blocky)
