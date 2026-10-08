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

Data blocks are stored on local Synology SHR-1 Btrfs storage pools across the [Synology RS2418RP+](../../Hardware/synology-nas.md), providing high-capacity, durable object storage for heavy data stores, VolSync cluster backups, PostgreSQL/MariaDB WAL archives, Loki log storage, and Thanos metric blocks. To optimize performance and eliminate HDD head thrashing from frequent metadata read/writes, metadata is decoupled from the spinning array and hosted on a dedicated external USB SSD mounted at `/volume2/Garage/meta_ssd`.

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
        - `/volume2/Garage/meta_ssd:/var/lib/garage/meta`: Dedicated USB SSD metadata volume (`noatime`)
        - `/volume2/Garage/data:/var/lib/garage/data`: Data blocks directory on Synology Btrfs volume

## Storage Architecture & SSD Mount

To ensure low SQLite latency and avoid contention with bulk data I/O, the metadata directory is placed on an external USB SSD rather than the mechanical drive array.

- **Drive UUID**: `05b4da7a-c71e-414e-9eb8-a1647b2ff91e`
- **Mount Point**: `/volume2/Garage/meta_ssd`
- **Mount Options**: `noatime`

### Boot Mount Script

Because external USB storage devices may take a few moments to initialize during DSM startup, a boot script is executed as `root` via Synology Task Scheduler (configured to trigger at boot-up). The script polls `blkid` for up to 30 seconds before mounting the drive by its UUID:

```bash
TARGET="/volume2/Garage/meta_ssd"
UUID="05b4da7a-c71e-414e-9eb8-a1647b2ff91e"

mkdir -p "$TARGET"

# Wait up to 30 seconds for the USB bus to detect the block device
for i in $(seq 1 30); do
  DEV=$(blkid -U "$UUID")
  if [ -n "$DEV" ]; then
    break
  fi
  sleep 1
done

# Mount by UUID if found and not already mounted
if [ -n "$DEV" ]; then
  if ! mountpoint -q "$TARGET"; then
    mount -U "$UUID" -o noatime "$TARGET"
  fi
fi
```

### Docker Service Dependency

To prevent Docker and Container Manager from starting Garage before the SSD mount point is ready (which would risk creating a blank local directory on `/volume2`), a systemd drop-in override is placed at `/etc/systemd/system/pkg-ContainerManager-dockerd.service.d/wait-for-usb.conf`:

```ini
[Unit]
After=syno-boot-done.service

[Service]
ExecStartPre=/bin/sh -c 'for i in $(seq 1 30); do /bin/mountpoint -q /volume2/Garage/meta_ssd && exit 0; sleep 1; done; echo "USB SSD mount timeout"; exit 1'
```

After modifying the drop-in, reload systemd:

```bash
sudo systemctl daemon-reload
```

### Metadata Migration

Existing metadata was moved from the Btrfs volume to the SSD mount using:

```bash
cp -a /volume2/Garage/meta/* /volume2/Garage/meta_ssd/
```

## Schedules & Backups

| Job Type                  | Schedule    | Description                                                                                                       |
| ------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------- |
| Garage Metadata Snapshots | `0 3 * * *` | Live metadata snapshot archived to `/volume2/Garage/backups/meta/` with 14-day retention                          |

### Automated Metadata Snapshot Script

A scheduled root task runs daily at 03:00 (`0 3 * * *`) to capture a live SQLite snapshot of Garage's metadata via the Garage CLI, compress it into an archive, and purge snapshots older than 14 days:

```bash
#!/bin/bash
set -e

BACKUP_DEST="/volume2/Garage/backups/meta"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
ARCHIVE_NAME="garage_meta_snapshot_${TIMESTAMP}.tar.gz"
mkdir -p "$BACKUP_DEST"
docker exec garage /garage meta snapshot
if [ -d "/volume2/Garage/meta_ssd/snapshots" ]; then
  tar -czf "${BACKUP_DEST}/${ARCHIVE_NAME}" -C /volume2/Garage/meta_ssd/snapshots .
  rm -rf /volume2/Garage/meta_ssd/snapshots/*
fi
find "$BACKUP_DEST" -type f -name "garage_meta_snapshot_*.tar.gz" -mtime +14 -delete
```

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `dxflrs/garage`
- **Upstream Repository**: [garage-storage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
