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

Data blocks are stored on local Synology SHR-1 Btrfs storage pools across the [Synology RS2418RP+](../../Hardware/synology-nas.md), providing high-capacity, durable object storage for heavy data stores, VolSync cluster backups, PostgreSQL/MariaDB WAL archives, Loki log storage, and Thanos metric blocks. To optimize performance and eliminate HDD head thrashing from frequent metadata read/writes, metadata is decoupled from the spinning array and hosted on a dedicated external USB SSD mounted at `/volume1/Garage/meta_ssd`.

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
    - **Image**: `dxflrs/garage:v2.6.0`
    - **Network Mode**: `host`
    - **Volumes**:
        - `./garage.toml:/etc/garage.toml:ro`: Cluster node configuration
        - `/volume1/Garage/meta_ssd:/var/lib/garage/meta`: Dedicated USB SSD metadata volume (`noatime`)
        - `/volume1/Garage/data:/var/lib/garage/data`: Data blocks directory on Synology Btrfs volume

## Storage Architecture & SSD Mount

To ensure low SQLite latency and avoid contention with bulk data I/O, the metadata directory is placed on an external USB SSD rather than the mechanical drive array.

- **Drive UUID**: `05b4da7a-c71e-414e-9eb8-a1647b2ff91e`
- **Mount Point**: `/volume1/Garage/meta_ssd`
- **Mount Options**: `noatime`

### Boot Mount Script

Because external USB storage devices may take a few moments to initialize during DSM startup, a boot script is executed as `root` via Synology Task Scheduler (configured to trigger at boot-up). The script polls `blkid` for up to 30 seconds before mounting the drive by its UUID:

```bash
TARGET="/volume1/Garage/meta_ssd"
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

To prevent Docker and Container Manager from starting Garage before the SSD mount point is ready (which would risk creating a blank local directory on `/volume1`), a systemd drop-in override is placed at `/etc/systemd/system/pkg-ContainerManager-dockerd.service.d/wait-for-usb.conf`:

```ini
[Unit]
After=syno-boot-done.service

[Service]
ExecStartPre=/bin/sh -c 'for i in $(seq 1 30); do grep -qs " /volume1/Garage/meta_ssd " /proc/mounts && exit 0; sleep 1; done; echo "USB SSD mount timeout"; exit 1'
```

After modifying the drop-in, reload systemd:

```bash
sudo systemctl daemon-reload
```

### Metadata Migration

Existing metadata was moved from the Btrfs volume to the SSD mount using:

```bash
cp -a /volume1/Garage/meta/* /volume1/Garage/meta_ssd/
```

## Runtime Worker Tuning & Scrubbing

Under heavy object churn (e.g., Thanos compaction, Loki retention, VolSync prunes, or lifecycle expirations), `block_resync_queue_length` can accumulate hundreds of thousands of unreferenced block deletions (`GarageHighBlockResyncQueue` alert).

By default, Garage runs a single resync worker (`resync-worker-count=1`) with `resync-tranquility=2`, which throttles deletions proportionally to HDD latency on `/volume1/Garage/data`. If Garage's background `Block scrub worker` is also running (`scrub-tranquility=4`), competing spinning-disk IOPS further slows deletion throughput.

> [!NOTE]
> Because `/volume1/Garage/data` resides on a Synology SHR-1 Btrfs volume, Btrfs already checksums data on every read and repairs bit-rot from parity during DSM's scheduled Btrfs Data Scrubbing. On a single-node Garage instance (`replication_factor = 1`), Garage's internal scrub can only detect corruption—not heal it—so pausing Garage's scrub while draining a large resync backlog carries no data-integrity risk.

### Tuning Resync Workers (Admin API v2)

On `ps02sn`, increasing `resync-worker-count` primarily increases **HDD metadata IOPS** on `/volume1/Garage/data` and **SQLite write-lock contention** on `/volume1/Garage/meta_ssd` (CPU impact is minimal). `resync-worker-count=4` with `resync-tranquility=0` is the recommended balance for draining a large deletion backlog without triggering `Sqlite: database is locked` errors:

```bash
GARAGE_A_ADMIN_TOKEN=$(kubectl -n garage-a get secret garage-token -o jsonpath='{.data.admin-token}' | base64 -d)

# Pause Garage block scrub while draining the resync queue
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"repairType":{"scrub":"pause"}}' "http://synology.alexlebens.dev:3903/v2/LaunchRepairOperation?node=self"

# Increase resync concurrency and remove inter-block throttle
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"variable":"resync-worker-count","value":"4"}' "http://synology.alexlebens.dev:3903/v2/SetWorkerVariable?node=self"
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"variable":"resync-tranquility","value":"0"}' "http://synology.alexlebens.dev:3903/v2/SetWorkerVariable?node=self"
```

These runtime settings persist until changed or the `garage` container restarts. Once `block_resync_queue_length` drains back to `0`, restore the defaults (and optionally resume the scrub from its saved progress):

```bash
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"variable":"resync-worker-count","value":"1"}' "http://synology.alexlebens.dev:3903/v2/SetWorkerVariable?node=self"
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"variable":"resync-tranquility","value":"2"}' "http://synology.alexlebens.dev:3903/v2/SetWorkerVariable?node=self"

# Optional: resume Garage scrub
curl -s -X POST -H "Authorization: Bearer ${GARAGE_A_ADMIN_TOKEN}" -H "Content-Type: application/json" \
  -d '{"repairType":{"scrub":"resume"}}' "http://synology.alexlebens.dev:3903/v2/LaunchRepairOperation?node=self"
```

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `dxflrs/garage`
- **Upstream Repository**: [garage-storage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
