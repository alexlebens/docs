---
title: Traefik
description: Edge reverse proxy and automated ACME SSL ingress on ps10rp
icon: simple/traefikproxy
---

<h1 align="center">Traefik</h1>

<figure markdown="span">
  ![Traefik](/images/logos/traefik.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Traefik edge reverse proxy running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Traefik acts as the ingress reverse proxy on `ps10rp` (PiBox), routing traffic to services like Gitea, Homepage, and Garage UI. It automatically manages Let's Encrypt wildcard TLS certificates for `*.lebens-home.net` via Cloudflare DNS challenge.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/traefik`
- **Containers**:
    - `traefik`:
        - **Image**: `ghcr.io/traefik/traefik:v3.7.13`
        - **Ports**: `80/tcp` (redirects to HTTPS), `443/tcp`
        - **Certificates**: Let's Encrypt wildcard TLS for `*.lebens-home.net` using Cloudflare DNS resolver
        - **Metrics**: Prometheus metrics exposed on port `9100`
        - **Provider**: Docker provider via `/var/run/docker.sock`
    - `tailscale-traefik`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `traefik-ps10rp`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/traefik/traefik`
- **Upstream Repository**: [traefik/traefik](https://github.com/traefik/traefik)
