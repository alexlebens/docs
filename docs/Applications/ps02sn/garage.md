---
title: Garage
description: Distributed S3-compatible object storage daemon on ps02sn
icon: material/harddisk
---

<h1 align="center">Garage</h1>

<figure markdown="span">
  ![Garage](/images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Garage S3-compatible object storage daemon running on ps02sn.</figcaption>
</figure>

</br>

## Notes

Garage is a lightweight, distributed object storage service implementing the Amazon S3 API. It is tailored for self-hosted and multi-node clusters across diverse hardware.

On `ps02sn`, Garage utilizes local Synology Btrfs storage pools to participate as a primary storage node in the distributed Garage cluster.

## Service Configuration

- **Host**: `ps02sn`
- **Compose Location**: `infrastructure/hosts/ps02sn/garage`
- **Container**: `garage`
    - **Image**: `dxflrs/garage:v2.4.1`
    - **Network Mode**: `host`
    - **Volumes**:
        - `./garage.toml:/etc/garage.toml:ro`: Cluster node configuration
        - `/volume2/Garage/meta:/var/lib/garage/meta`: Metadata directory on Synology volume
        - `/volume2/Garage/data:/var/lib/garage/data`: Data blocks directory on Synology volume

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dxflrs/garage`
- **Upstream Repository**: [garage-storage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
