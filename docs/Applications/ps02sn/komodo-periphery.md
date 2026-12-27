---
title: Komodo Periphery
description: Edge agent managing Docker Compose stacks on ps02sn
icon: material/server-network
---

<h1 align="center">Komodo Periphery</h1>

<figure markdown="span">
  ![Komodo Periphery](/images/logos/komodo.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Komodo Periphery management agent on ps02sn.</figcaption>
</figure>

</br>

## Notes

Komodo Periphery is a lightweight agent deployed on remote Docker hosts to communicate securely with a central Komodo Core instance.

On `ps02sn`, the periphery agent manages Compose stacks, executes deployments, and monitors container health across Synology storage services.

For host-level Docker daemon permissions, SSH user home setup, and Compose CLI upgrade on `ps02sn`, see the [Synology Docker & GitOps Setup Guide](../../Infrastructure/Configuration/synology-docker.md).

## Service Configuration

- **Host**: `ps02sn`
- **Compose Location**: `infrastructure/hosts/ps02sn/komodo-periphery`
- **Container**: `komodo-periphery`
    - **Image**: `ghcr.io/moghtech/komodo-periphery:2.3.4`
    - **Port**: `8120/tcp`
    - **Environment**:
        - `PERIPHERY_PORT=8120`
        - `PERIPHERY_CORE_ADDRESS=https://komodo.alexlebens.dev`
        - `PERIPHERY_CONNECT_AS=ps02sn`
        - `PERIPHERY_ROOT_DIRECTORY=/volume1/docker/komodo-periphery`
    - **Volumes**:
        - `/var/run/docker.sock:/var/run/docker.sock`: Host Docker daemon socket
        - `/proc:/proc`: Host process inspection
        - `/volume1/docker/komodo-periphery:/volume1/docker/komodo-periphery`: Root state directory
        - `keys:/config/keys`: Authentication keys

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `ghcr.io/moghtech/komodo-periphery`
- **Upstream Repository**: [mogh/komodo](https://github.com/moghtech/komodo)
