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

### Networking & Ingress Architecture

- **Tailscale TCP Forwarding (`serve.json`)**: Configured with raw `TCPForward` for ports `3900` (S3 API), `3901` (RPC), `3902` (S3 Web), and `3903` (Admin API) to `127.0.0.1`. Bypasses Tailscale TLS termination so incoming connections over the WireGuard tunnel communicate with Garage via plain HTTP/TCP without double-TLS handshake mismatches.
- **Cluster Ingress (`cl01tl`)**: The Kubernetes cluster terminates public TLS at `traefik-gateway` for `https://c.s3.alexlebens.dev` and forwards cleartext HTTP to `garage-ps10rp-backend:3900`.
- **Direct Tailnet Connectivity**: Nodes on the tailnet reach S3 directly using `http://garage-ps10rp:3900` or the node IP.
- **Storage Hardening & SQLite Recovery**: See [PiBox Storage & Kernel Hardening (`ps10rp`)](../../Infrastructure/Configuration/pibox-storage-hardening.md) for the SATA/Btrfs kernel tuning (`noncqtrim`, `pcie_aspm=off`) and the SQLite Merkle tree repair procedure.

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
