---
title: Tailscale Subnet Router
description: Edge subnet router advertising local network routes on ps10rp
icon: simple/tailscale
---

<h1 align="center">Tailscale Subnet Router</h1>

<figure markdown="span">
  ![Tailscale Subnet Router](/images/logos/tailscale.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Tailscale subnet router container on ps10rp.</figcaption>
</figure>

</br>

## Notes

The Tailscale Subnet Router container on `ps10rp` (PiBox) provides secure, authenticated site-to-site access from any authorized device on the tailnet into the local homelab management subnet (`192.168.5.0/24`).

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/tailscale-subnet`
- **Container**: `tailscale-subnet`
    - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
    - **Hostname**: `subnet-router-local-ps10rp`
    - **Advertised Routes**: `192.168.5.0/24`
    - **Network Mode**: `host`
    - **Extra Arguments**: `--stateful-filtering=false --snat-subnet-routes=false`
    - **Security**: Linux capabilities `net_admin`, `net_raw`, `sys_module`

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `ghcr.io/tailscale/tailscale`
- **Documentation**: [Tailscale Subnet Routers](https://tailscale.com/kb/1019/subnets)
