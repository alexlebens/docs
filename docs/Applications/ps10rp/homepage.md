---
title: Homepage
description: Modern, highly customizable dashboard running on ps10rp
icon: simple/homepage
---

<h1 align="center">Homepage</h1>

<figure markdown="span">
  ![Homepage](/images/logos/homepage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Homepage application dashboard running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Homepage provides an application dashboard displaying homelab service status, hardware stats, and quick links.

Deployed on `ps10rp` (PiBox) alongside a secure Docker socket proxy, routed via Traefik at `www.lebens-home.net` and exposed to Tailscale as `home-ps10rp`.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/homepage`
- **Containers**:
    - `homepage`:
        - **Image**: `ghcr.io/gethomepage/homepage:v2.4.0`
        - **Allowed Hosts**: `www.lebens-home.net`
        - **Port**: `3000` (routed via Traefik ingress)
        - **Volumes**: `${PWD}/homepage_config:/app/config:ro`
    - `dockerproxy`:
        - **Image**: `ghcr.io/tecnativa/docker-socket-proxy:v0.5.0`
        - **Function**: Exposes restricted read-only Docker metrics and status to Homepage
    - `tailscale-homepage`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `home-ps10rp`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/gethomepage/homepage`
- **Upstream Repository**: [gethomepage/homepage](https://github.com/gethomepage/homepage)
