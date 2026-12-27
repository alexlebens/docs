---
title: Komodo Periphery
description: Edge agent managing Docker Compose stacks on ps10rp
icon: material/server-network
---

<h1 align="center">Komodo Periphery</h1>

<figure markdown="span">
  ![Komodo Periphery](/images/logos/komodo.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Komodo Periphery agent running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Komodo Periphery manages Docker containers and Compose deployments on the PiBox (`ps10rp`).

Communicates with the central Komodo Core instance over TLS to synchronize stack definitions and monitor container state.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/komodo-periphery`
- **Container**: `komodo-periphery`
    - **Image**: `ghcr.io/moghtech/komodo-periphery:2.3.3`
    - **Port**: `8120/tcp`
    - **Volumes**:
        - `/var/run/docker.sock:/var/run/docker.sock`
        - `/proc:/proc`
        - `keys:/config/keys`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/moghtech/komodo-periphery`
- **Upstream Repository**: [mogh/komodo](https://github.com/moghtech/komodo)
