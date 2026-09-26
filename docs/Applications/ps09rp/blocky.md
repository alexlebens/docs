---
title: Blocky
description: Secondary DNS proxy, ad-blocker, and PowerDNS backend on ps09rp
icon: simple/adblock
---

<h1 align="center">Blocky</h1>

<figure markdown="span">
  ![Blocky](/images/logos/blocky.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Secondary Blocky and PowerDNS resolver on ps09rp.</figcaption>
</figure>

</br>

## Notes

Blocky runs on `ps09rp` as the secondary local DNS resolver, paired with PowerDNS for local domain records. Together with `ps08rp`, it provides high-availability DNS across the home network.

## Service Configuration

- **Host**: `ps09rp`
- **Compose Location**: `infrastructure/hosts/ps09rp/blocky`
- **Containers**:
    - `blocky`:
        - **Image**: `ghcr.io/0xerr0r/blocky:v0.35.0`
        - **Ports**: `53/tcp`, `53/udp`, `8081/tcp`
        - **Volumes**: `./config.yml:/app/config.yml`
    - `powerdns`:
        - **Image**: `powerdns/pdns-auth-48:4.8.5`
        - **Port**: `5353/tcp` (shares network namespace with `blocky`)
        - **Backend**: SQLite database (`/config/pdns.sqlite3`)
    - `tailscale-blocky`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `blocky-ps09rp`

## Schedules & Backups

| Job Type         | Schedule        |
| ---------------- | --------------- |
| Postgres Backups | `0 25 15 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/0xerr0r/blocky`
- **Upstream Repository**: [0xERR0R/blocky](https://github.com/0xERR0R/blocky)
