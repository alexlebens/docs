---
title: Garage
description: Distributed S3-compatible object storage node and Web UI on ps10rp
icon: material/harddisk
---

<h1 align="center">Garage</h1>

<figure markdown="span">
  ![Garage](/images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Garage object storage and Web UI on ps10rp.</figcaption>
</figure>

</br>

## Notes

Garage provides distributed S3-compatible object storage across edge hardware. On `ps10rp`, it provides storage and management services paired with Garage Web UI.

Exposed via Traefik at `garage-ui.lebens-home.net`, across the tailnet as `garage-ps10rp` and `garage-ui-ps10rp`, and routed through the `cl01tl` cluster gateway via the Tailscale operator at `https://c.s3.alexlebens.dev` (`*.c.s3.alexlebens.dev`) and `https://c-ui.s3.alexlebens.dev`.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/garage`
- **Containers**:
    - `garage`:
        - **Image**: `dxflrs/garage:v2.4.1`
        - **Volumes**:
            - `${PWD}/garage.toml:/etc/garage.toml:ro`
            - `meta:/var/lib/garage/meta`
            - `data:/var/lib/garage/data`
    - `garage-ui`:
        - **Image**: `noooste/garage-ui:v0.13.0`
        - **Port**: `8080` (routed via Traefik ingress)
        - **Hostname**: `garage-ui.lebens-home.net`
    - `tailscale-garage`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `garage-ps10rp`
    - `tailscale-garage-ui`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `garage-ui-ps10rp`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dxflrs/garage`
- **Upstream Repository**: [garage-storage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
- **Web UI Repository**: [noooste/garage-ui](https://github.com/noooste/garage-ui)
