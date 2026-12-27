---
title: Synology NFS Block Size Tuning (ps02sn)
description: Raising Synology DSM nfsd max_block_size to 1 MiB and matching client mount options on cl01tl
icon: simple/synology
---

<h1 align="center">Synology NFS Block Size Tuning on ps02sn</h1>

<figure markdown="span">
  ![Synology RS2418RP+](/images/devices/synology-RS2418RP.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Raising nfsd max_block_size to 1 MiB on ps02sn and matching NFSv4.1 client mount options on cl01tl.</figcaption>
</figure>

</br>

## Overview

Synology DSM's web UI caps the NFS read/write packet size at **32 KB**. Because Linux NFSv4.1 negotiates `min(client, server)` for `rsize` and `wsize`, Kubernetes clients requesting larger blocks are clamped down to the server ceiling unless `/proc/fs/nfsd/max_block_size` is raised before `nfsd` starts.

Increasing `max_block_size` to **`1048576` (1 MiB)** reduces the number of RPC round-trips and IOPS per MB/s on `ps02sn`'s spinning RAID6 array during large sequential media workloads (such as [Tdarr](../../Applications/cl01tl/tdarr.md)).

---

## Implementation

### 1. DSM UI Setting

Open **Control Panel** &rarr; **File Services** &rarr; **NFS** &rarr; **Advanced Settings** and set the **Read/Write packet size** to the maximum available value (32 KB in the DSM UI).

### 2. Systemd Oneshot Unit on `ps02sn`

Create `/etc/systemd/system/custom-nfs-tune.service` to raise `max_block_size` to 1 MiB before `nfs-server.service` spawns kernel threads:

```ini
[Unit]
Description=Set NFS max_block_size to 1MB
Before=nfs-server.service

[Service]
Type=oneshot
ExecStart=/bin/sh -c 'grep -qs " /proc/fs/nfsd " /proc/mounts || mount -t nfsd nfsd /proc/fs/nfsd; echo 1048576 > /proc/fs/nfsd/max_block_size'
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

Enable the unit so it runs on boot:

```bash
systemctl daemon-reload
systemctl enable custom-nfs-tune.service
```

> [!NOTE]
> Writing `/proc/fs/nfsd/max_block_size` fails with `EBUSY` once `nfsd` threads are already running. Reboot `ps02sn` (or stop `nfs-server.service` first before starting `custom-nfs-tune.service`) for the change to take effect.

> [!IMPORTANT]
> Major DSM OS updates can wipe custom unit files under `/etc/systemd/system/`. Re-verify `max_block_size` after DSM upgrades and recreate/re-enable the unit if it reverts to `32768`.

### 3. Kubernetes Client `mountOptions`

All 24 `cl01tl` NFS `PersistentVolume` files (38 PVs total) use identical `mountOptions` to match the server ceiling and avoid Linux NFS superblock-sharing option mismatches when multiple pods share a node:

```yaml
mountOptions:
    - vers=4
    - minorversion=1
    - rsize=1048576
    - wsize=1048576
    - noatime
```

Restart the workload pods after syncing the updated `PersistentVolume` so the node remounts NFS with the new options.

---

## Verification

On `ps02sn`, confirm the active kernel block size and unit status:

```bash
cat /proc/fs/nfsd/max_block_size
# Expected: 1048576

systemctl status custom-nfs-tune.service --no-pager
```

---

## Related Documentation

- [ps02sn Hardware Overview](../../Hardware/synology-nas.md)
- [Synology Docker & GitOps Setup](synology-docker.md)
- [Synology Centralized Syslog Configuration](synology-logging.md)
- [Tdarr Application Docs](../../Applications/cl01tl/tdarr.md)
