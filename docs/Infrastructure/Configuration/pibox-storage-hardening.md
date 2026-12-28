---
title: PiBox Storage & Kernel Hardening (ps10rp)
description: SATA NCQ TRIM quirks, PCIe ASPM tuning, Btrfs RAID1 mount configuration, hardware watchdog, persistent journald, and Garage SQLite Merkle tree recovery on ps10rp
icon: simple/raspberrypi
---

<h1 align="center">PiBox Storage &amp; Kernel Hardening on ps10rp</h1>

<figure markdown="span">
  ![PiBox](/images/devices/pibox.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Kernel, PCIe SATA, Btrfs RAID1, systemd watchdog, and Garage SQLite recovery configuration for the KubeSail PiBox NAS (ps10rp).</figcaption>
</figure>

</br>

## Overview & Storage Topology

`ps10rp` ([Hardware Overview](../../Hardware/Raspberry%20Pi/ps10rp.md)) is a Raspberry Pi Compute Module 4 (8 GB RAM, Broadcom BCM2711) housed in a KubeSail PiBox 2-bay SATA NAS enclosure. It serves as the isolated on-premise secondary storage and edge backup node, running [Tier C Garage S3](../../Applications/ps10rp/garage.md), standalone [Gitea](../../Applications/ps10rp/gitea.md), DNS, and monitoring containers backed by `/mnt/data` (both Docker volumes and Docker's `btrfs` storage driver under `/mnt/data/docker/btrfs`).

```mermaid
flowchart TD
    SoC["BCM2711 SoC (CM4 8 GB)"] --> PCIe["PCIe 2.0 x1 Root Port (00:00.0)"]
    PCIe --> ASM["ASMedia ASM1061 AHCI SATA Controller (01:00.0)"]
    ASM --> SDA["ata1.00 (/dev/sda): Samsung PM863a MZ7LM1T9HMJP (1.92 TB)"]
    ASM --> SDB["ata2.00 (/dev/sdb): Crucial MX500 CT2000MX500SSD1 (2.0 TB)"]
    SDA --> Btrfs["Btrfs RAID1 (/mnt/data & /mnt/data/docker/btrfs)"]
    SDB --> Btrfs
    Btrfs --> Workloads["Garage S3 (db.sqlite + blocks) & Docker Containers"]
```

### Hardware & Storage Reference Matrix

| Component           | Identifier / Path       | Model / Spec                                 | Role & Notes                                                        |
| :------------------ | :---------------------- | :------------------------------------------- | :------------------------------------------------------------------ |
| **PCIe Root Port**  | `00:00.0` (`14e4:2711`) | Broadcom BCM2711 PCIe Bridge (`5.0 GT/s x1`) | Bridges SoC to internal SATA controller                             |
| **SATA Controller** | `01:00.0` (`1b21:0611`) | ASMedia ASM1061 (`ahci`, 32 NCQ slots)       | 2-port 6.0 Gbps AHCI controller                                     |
| **Bay 1 SSD**       | `ata1.00` (`/dev/sda`)  | `SAMSUNG MZ7LM1T9HMJP-00003` (rev `0F3Q`)    | Btrfs RAID1 `devid 3` (`1.75 TiB`); requires `noncqtrim`            |
| **Bay 2 SSD**       | `ata2.00` (`/dev/sdb`)  | `CT2000MX500SSD1` (rev `043`)                | Btrfs RAID1 `devid 2` (`1.82 TiB`); quirked `NO_NCQ_TRIM` in kernel |
| **OS Root**         | `/dev/mmcblk0p2`        | MicroSD (`ext4`, `6.6G`)                     | Root filesystem and `/var/log/journal`                              |

---

## Root Cause Analysis of Host Freezes

Two interacting hardware/kernel issues caused `ps10rp` to wedge its storage bus and go completely offline (requiring physical power cycles and triggering `ExternalNodeDiskIOSaturation` alerts):

### 1. Samsung PM863a (`ata1.00`) Queued NCQ TRIM Firmware Hang

Linux 6.2+ enables `discard=async` by default on Btrfs SSD mounts. The kernel's `libata` quirk table (`ATA_HORKAGE_NO_NCQ_TRIM`) blacklists `"CT*MX500*"` and consumer `"Samsung SSD 8*"`, so `/dev/sdb` (`CT2000MX500SSD1`) automatically uses non-queued DSM TRIM (`~0.15 ms` per discard, zero errors).

However, the enterprise OEM model string `"SAMSUNG MZ7LM*"` is not matched by `"Samsung SSD 8*"`, so `libata` leaves `NCQ-sndrcv` (`SEND FPDMA QUEUED`, opcode `0x64/01`) enabled on `ata1.00` (`/dev/sda`). Whenever Btrfs `discard=async` issues `SEND FPDMA QUEUED` alongside queued NCQ reads/writes, `ata1.00` locks its 32-slot command queue for 30 seconds (`cmd_age=30s`), generating repeated SATA timeouts and link resets:

```text
ata1.00: exception Emask 0x0 SAct 0xffffffff SErr 0x0 action 0x6 frozen
ata1.00: failed command: SEND FPDMA QUEUED
         cmd 64/01:30:00:00:00/00:00:00:00:00/a0 tag 6 ncq dma 512 out
ata1: hard resetting link
```

### 2. ASMedia ASM1061 (`1b21:0611`) + PCIe ASPM (`powersave`) Link Timeouts

By default, `/sys/module/pcie_aspm/parameters/policy` uses `powersave`, enabling `ASPM L0s L1` on the BCM2711 &rarr; ASM1061 PCIe link. Under load, `lspci -vvv` reported PCIe Replay Timer Timeouts (`CESta: Timeout+`) on `00:00.0` and endpoint correctable errors (`DevSta: CorrErr+`) on `01:00.0`. Repeated `ata1` hard resets during heavy Btrfs I/O while ASPM `L0s/L1` is active can wedge the ASM1061 AHCI controller, blocking all Docker containers backed by `/mnt/data/docker/btrfs` in uninterruptible sleep (`D` state).

> [!NOTE]
> Corrupted SQLite Merkle tree rows in Garage amplified this failure mode by causing `version Merkle` and `block_ref Merkle` background workers to fail and roll back transactions every ~10 seconds, generating continuous Btrfs CoW writes and async TRIMs.

---

## Host & Kernel Hardening Configuration

### 1. Kernel Command Line (`/boot/firmware/cmdline.txt`)

Disable Queued NCQ TRIM specifically on `ata1.00` (`/dev/sda`) while keeping standard 32-slot NCQ for reads/writes, and disable PCIe ASPM across reboots by appending `libata.force=1.00:noncqtrim pcie_aspm=off` to `/boot/firmware/cmdline.txt`:

```text
console=serial0,115200 console=tty1 root=PARTUUID=c264370b-02 rootfstype=ext4 fsck.repair=yes rootwait cfg80211.ieee80211_regdom=US libata.force=1.00:noncqtrim pcie_aspm=off
```

To switch PCIe ASPM to `performance` at runtime without rebooting:

```bash
echo performance | sudo tee /sys/module/pcie_aspm/parameters/policy
```

### 2. Btrfs RAID1 Systemd Mount Unit (`/etc/systemd/system/mnt-data.mount`)

Ensure `/mnt/data` mounts cleanly with valid Btrfs compression and `noatime` options (replacing an earlier `compress=zstdy` typo):

```ini
[Unit]
Description=Data mount of btrfs filesystem containing sda and sdb
Before=docker.service

[Mount]
What=/dev/sda
Where=/mnt/data
Type=btrfs
Options=defaults,rw,exec,suid,noatime,compress=zstd:3,discard=async
TimeoutSec=600

[Install]
WantedBy=multi-user.target
```

Reload systemd after editing:

```bash
sudo systemctl daemon-reload
```

### 3. Broadcom BCM2835 Hardware Watchdog (`/etc/systemd/system.conf.d/watchdog.conf`)

Enable systemd management of `/dev/watchdog0` (`bcm2835_wdt`) so the Pi automatically resets within 15 seconds if the kernel or PCIe bus ever hangs:

```ini
[Manager]
RuntimeWatchdogSec=15s
RebootWatchdogSec=2min
```

Apply and verify without rebooting:

```bash
sudo systemctl daemon-reexec
sudo wdctl
```

### 4. Bounded Persistent Systemd Journal (`/etc/systemd/journald.conf`)

Switch `journald` from RAM-only `Storage=volatile` to `Storage=persistent` with a 100 MB cap so pre-crash kernel logs survive power cycles in `/var/log/journal` and are tailed to Loki by [Grafana Alloy](../../Applications/ps10rp/alloy.md):

```ini
[Journal]
Storage=persistent
SystemMaxUse=100M
MaxLevelStore=info
MaxLevelSyslog=info
```

Restart `systemd-journald` and flush existing runtime logs to disk:

```bash
sudo systemctl restart systemd-journald
sudo journalctl --flush
```

### 5. Headless Service Cleanup (`lightdm.service`)

Disable `lightdm.service` so the desktop display manager does not fail-loop on boot on this headless NAS:

```bash
sudo systemctl disable --now lightdm.service
sudo systemctl reset-failed lightdm.service
```

---

## Garage SQLite Merkle Tree Recovery Runbook

### Symptoms

After an unclean power loss or `sqlite3 .recover`, Garage's `version Merkle` and `block_ref Merkle` workers fail every ~10 seconds and roll back transactions, leaving `MklTodo` stuck above `0`:

```text
ERROR garage_util::background::worker: Error in worker version Merkle (TID 43): Messagepack decode error: IO error while reading marker: failed to fill whole buffer
ERROR garage_util::background::worker: Error in worker block_ref Merkle (TID 47): Messagepack decode error: invalid type: integer `0`, expected a tuple of size 2
```

Inspect worker queues and table statistics:

```bash
docker exec garage /garage stats
docker exec garage /garage worker list
```

### SQLite Merkle Tree Encoding (`db.sqlite`)

In Garage v2's SQLite metadata engine (`/var/lib/garage/meta/db.sqlite`), each replicated table has a `<table_name>_COLON_merkle_tree` table with binary `(k BLOB PRIMARY KEY, v BLOB)` rows:

- **Keys (`k`)**: Prefix keys starting with `0x00`, followed by the first byte of `table_k` and prefix bytes of `blake2b_512(table_k)[:32]`.
- **Values (`v`)**: MessagePack-encoded `MerkleNode` enum variants:
    - `Leaf(Vec<u8>, Hash)`: `\x81\xa4Leaf\x92` + MessagePack `u8` array of `table_k` + `\xc4\x20` + 32-byte hash.
    - `Intermediate(Vec<(u8, Hash)>)`: `\x81\xacIntermediate` + array header (`\x90`–`\x9f` for `<= 15` items, or `\xdc` + big-endian `u16`) + entries of `\x92` + `u8` child index (`0x00`–`0x7f` or `\xcc\x80`–`\xff`) + `\xc4\x20` + `blake2b_512(child_v)[:32]`.

### Recovery Procedure

1. **Stop `garage` and back up `db.sqlite`** (including any `-wal` / `-shm` files):

    ```bash
    docker stop garage
    META_DIR="/mnt/data/docker/volumes/garage-ps10rp_meta/_data"
    sudo cp -a "$META_DIR/db.sqlite" "$META_DIR/db.sqlite.pre-fix.bak"
    ```

2. **Repair corrupted rows and missing parents deterministically**:
   Run a read/write Python script (as `root`) against `$META_DIR/db.sqlite` to:
    - Drop any `lost_and_found*` recovery tables.
    - Remove non-table rows (`length(k) != 32` or values not starting with `0x47 0x30` `"G0"`) accidentally placed into `tree_version_COLON_table` during prior recovery.
    - Reconstruct any empty (`0`-byte), MessagePack-corrupted, missing-parent, or unsplit-`Leaf` nodes in `tree_version_COLON_merkle_tree` and `tree_block_ref_COLON_merkle_tree` bottom-up from their child rows using `make_intermediate` (`blake2b(cv, digest_size=64).digest()[:32]`).
    - Validate 0 MessagePack decode errors, 0 missing parents, and 0 leaves with children before committing, then run `PRAGMA wal_checkpoint(TRUNCATE)`.

    ```python
    import hashlib
    import sqlite3
    import struct

    def next_prefix(p: bytes) -> bytes:
        b = bytearray(p)
        for i in range(len(b) - 1, -1, -1):
            if b[i] < 0xFF:
                b[i] += 1
                return bytes(b[: i + 1])
        return b"\xff" * (len(p) + 1)

    def make_intermediate(children_dict: dict[int, bytes]) -> bytes:
        items = sorted(children_dict.items())
        n = len(items)
        hdr = b"\x81\xacIntermediate" + (
            bytes([0x90 + n]) if n <= 15 else b"\xdc" + struct.pack(">H", n)
        )
        body = b""
        for idx, cv in items:
            idx_bytes = bytes([idx]) if idx <= 0x7F else bytes([0xCC, idx])
            ch = hashlib.blake2b(cv, digest_size=64).digest()[:32]
            body += b"\x92" + idx_bytes + b"\xc4\x20" + ch
        return hdr + body
    ```

3. **Restart `garage` and its Tailscale sidecar** (`tailscale-garage` uses `network_mode: service:garage` and must be restarted so it attaches to the recreated network namespace):

    ```bash
    docker start garage
    docker restart tailscale-garage
    ```

4. **Verify worker drainage and delete the temporary backup**:

    ```bash
    docker exec garage /garage stats
    docker exec garage /garage worker list
    docker logs --since 1m garage
    docker exec tailscale-garage tailscale status

    # Once MklTodo is 0 across all tables and no errors appear in logs:
    sudo rm -f /mnt/data/docker/volumes/garage-ps10rp_meta/_data/db.sqlite*.pre-fix.bak
    ```

---

## Related Documentation

- [ps10rp Hardware Overview](../../Hardware/Raspberry%20Pi/ps10rp.md)
- [Garage on ps10rp](../../Applications/ps10rp/garage.md)
- [Grafana Alloy on ps10rp](../../Applications/ps10rp/alloy.md)
- [Object Storage Architecture](object-storage.md)
