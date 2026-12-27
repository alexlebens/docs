---
title: Komodo Periphery
description: Edge agent managing Docker Compose stacks on pd05wd
icon: material/server-network
---

<h1 align="center">Komodo Periphery (pd05wd)</h1>

<figure markdown="span">
  ![Komodo Periphery](/images/logos/komodo.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Komodo Periphery agent running on pd05wd.</figcaption>
</figure>

</br>

## Notes

Komodo Periphery manages Docker containers and Compose deployments on the Windows workstation (`pd05wd`) via Docker Desktop's WSL 2 engine.

It communicates with the central Komodo Core instance over direct high-speed inter-VLAN routing (`8120/tcp`), with an optional Tailscale sidecar fallback (`komodo-periphery-pd05wd`).

## Service Configuration

- **Host**: `pd05wd`
- **Compose Location**: `infrastructure/hosts/pd05wd/komodo-periphery`
- **Container**: `komodo-periphery`
    - **Image**: `ghcr.io/moghtech/komodo-periphery:2.3.4`
    - **Port**: `8120/tcp` (Direct LAN / UniFi inter-VLAN connection)
    - **Volumes**:
        - `/var/run/docker.sock:/var/run/docker.sock`
        - `keys:/config/keys`
- **Tailscale Sidecar**: `tailscale-komodo-periphery`
    - **Hostname**: `komodo-periphery-pd05wd`
    - **Network**: Service mode (`service:komodo-periphery`)

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/moghtech/komodo-periphery`
- **Upstream Repository**: [mogh/komodo](https://github.com/moghtech/komodo)
