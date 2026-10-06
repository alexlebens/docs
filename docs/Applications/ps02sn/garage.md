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

Garage is a lightweight, distributed object storage service implementing the Amazon S3 API. On `ps02sn`, Garage runs natively via Docker Compose as the primary **Tier A (`a_ps02sn`)** bulk object storage engine.

Backed by local Synology SHR-1 Btrfs storage pools across the [Synology RS2418RP+](../../Hardware/synology-nas.md), it provides high-capacity, durable object storage for heavy data stores, VolSync cluster backups, PostgreSQL/MariaDB WAL archives, Loki log storage, and Thanos metric blocks.

Management UI, Pocket ID Single Sign-On, and Prometheus scraping are integrated into Kubernetes via the [Garage Cluster A](../cl01tl/garage-a.md) Helm chart.

### Network Endpoints & Ports

- **S3 API Port (`3900`)**: `http://synology.alexlebens.dev:3900` (`http://10.232.1.61:3900`)
- **Cluster RPC Port (`3901`)**: Inter-node cluster communication and synchronization.
- **Web API Port (`3902`)**: S3 static website hosting endpoint.
- **Admin & Telemetry Port (`3903`)**: `http://synology.alexlebens.dev:3903` (scraped by Prometheus via Kubernetes `ScrapeConfig` in `garage-a`).

## Service Configuration

- **Host**: `ps02sn`
- **Compose Location**: `infrastructure/hosts/ps02sn/garage`
- **Container**: `garage`
    - **Image**: `dxflrs/garage:v2.4.1`
    - **Network Mode**: `host`
    - **Volumes**:
        - `./garage.toml:/etc/garage.toml:ro`: Cluster node configuration
        - `/volume2/Garage/meta:/var/lib/garage/meta`: Metadata directory on Synology Btrfs volume
        - `/volume2/Garage/data:/var/lib/garage/data`: Data blocks directory on Synology Btrfs volume

## Schedules & Backups

_No automated backup schedules configured on the daemon itself. Offsite disaster recovery replication to Tier D (Backblaze B2) is scheduled per-bucket via Kubernetes Rclone CronJobs._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dxflrs/garage`
- **Upstream Repository**: [garage-storage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
