---
title: volsync-target
description: Declarative PersistentVolumeClaim (PVC) backup and disaster recovery using VolSync and Restic.
icon: material/database-sync
---

<h1 align="center">volsync-target</h1>

<figure markdown="span">
  ![VolSync Logo](/images/logos/volsync.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Declarative PersistentVolumeClaim (PVC) disaster recovery using VolSync and Restic snapshots.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target" class="md-button md-button--primary">Chart Source</a>
  <a href="https://volsync.readthedocs.io" class="md-button">VolSync Docs</a>
  <a href="../Applications/cl01tl/volsync.md" class="md-button">VolSync Operator Doc</a>
</div>

</br>

## Overview

The `volsync-target` chart automates asynchronous disaster recovery and backup replication for stateful Kubernetes workloads by provisioning [VolSync](https://volsync.readthedocs.io) `ReplicationSource` Custom Resources targeting specific PersistentVolumeClaims (PVCs).

Using the battle-tested [Restic](https://restic.net/) mover, `volsync-target` takes consistent volume snapshots without taking applications offline, encrypts the data, and deduplicates blocks before transmitting them to multi-tier offsite destinations.

### Key Features

- **PVC Targeted Backups:** Point the chart directly at an existing PVC (`pvcTarget: data`) to orchestrate backups without modifying application deployment manifests.
- **Consistent Volume Snapshots:** Leverages CSI VolumeSnapshots (`ceph-blockpool-snapshot`) via the `Snapshot` copy method to ensure data consistency during active database or file writes.
- **Multi-Destination Backup Tiers:**
    - **Local Tier:** High-frequency snapshots to in-cluster [Garage S3](../Applications/cl01tl/garage-operator.md) for fast recoveries.
    - **Remote Tier:** Secondary copies replicated to a separate node (e.g. Raspberry Pi cluster [ps10rp](../Hardware/Raspberry%20Pi/ps10rp.md) via Tailscale).
    - **External Tier:** Weekly offsite archives encrypted and replicated directly to Backblaze B2.
- **Grandfather-Father-Son Retention:** Built-in pruning policies preserving hourly, daily, weekly, and monthly snapshots.
- **OpenBao Credential Integration:** External Secrets Operator provisions Restic repository passwords and S3 keys dynamically from OpenBao.
- **Observability:** Built-in `PrometheusRule` alerting when replication cycles fail or synchronization is delayed.

---

## Replication Flow

```
                      ┌───────────────────────────────┐
                      │ Application Persistent Volume │
                      │       (e.g., `data` PVC)      │
                      └───────────────┬───────────────┘
                                      │
                   CSI Snapshot via   │ ceph-blockpool-snapshot
                   VolumeSnapshot API ▼
                      ┌───────────────────────────────┐
                      │    Temporary VolumeSnapshot   │
                      └───────────────┬───────────────┘
                                      │
                   Mount & Deduplicate│ via VolSync Restic Mover
                   (Encrypted Chunks) ▼
                      ┌───────────────────────────────┐
                      │      VolSync Restic Pod       │
                      └───────┬───────────────┬───────┘
                              │               │
        Daily Local Sync      │               │ Weekly Offsite Sync
                              ▼               ▼
               ┌──────────────────────┐      ┌──────────────────────┐
               │   Local Garage S3    │      │     Backblaze B2     │
               │ (Short-Term Restore) │      │  (Disaster Recovery) │
               └──────────────────────┘      └──────────────────────┘
```

---

## Configuration Reference

### Target & Volume Settings

| Parameter                | Type    | Default    | Description                                            |
| :----------------------- | :------ | :--------- | :----------------------------------------------------- |
| `pvcTarget`              | string  | `"data"`   | Name of the target PersistentVolumeClaim to back up.   |
| `nameOverride`           | string  | `""`       | Name override. Defaults to `<pvcTarget>-backup`.       |
| `kubernetesClusterName`  | string  | `"cl01tl"` | Source cluster identifier included in backup metadata. |
| `prometheusRule.enabled` | boolean | `true`     | Deploy Prometheus alerts for replication failures.     |

### Destination Tiers

The chart provides three preconfigured destination tiers:

#### 1. `external` (Backblaze B2 - Offsite)

Enabled by default (`external.enabled: true`):

| Parameter                                 | Type    | Default                                   | Description                                                   |
| :---------------------------------------- | :------ | :---------------------------------------- | :------------------------------------------------------------ |
| `external.schedule`                       | string  | `"0 9 * * 0"`                             | Runs weekly on Sunday at 9:00 AM.                             |
| `external.restic.copyMethod`              | string  | `"Snapshot"`                              | Snapshot method (`Snapshot`, `Direct`, `Clone`).              |
| `external.restic.storageClassName`        | string  | `"ceph-block"`                            | StorageClass used for temporary mover pods.                   |
| `external.restic.volumeSnapshotClassName` | string  | `"ceph-blockpool-snapshot"`               | CSI snapshot class.                                           |
| `external.restic.retain.weekly`           | integer | `12`                                      | Keep 12 weekly snapshots.                                     |
| `external.restic.pruneIntervalDays`       | integer | `35`                                      | Reclaim storage by purging unreferenced blocks every 35 days. |
| `external.externalSecret.credentialPath`  | string  | `"/backblaze/home-infra/volsync-backups"` | OpenBao path for credentials.                                 |

#### 2. `local` (In-Cluster Garage S3)

Designed for fast local restores:

| Parameter                             | Type    | Default                                | Description                     |
| :------------------------------------ | :------ | :------------------------------------- | :------------------------------ |
| `local.enabled`                       | boolean | `false`                                | Enable daily local S3 backup.   |
| `local.schedule`                      | string  | `"0 8 * * *"`                          | Runs daily at 8:00 AM.          |
| `local.restic.retain.daily`           | integer | `7`                                    | Retain 7 daily snapshots.       |
| `local.restic.retain.weekly`          | integer | `4`                                    | Retain 4 weekly snapshots.      |
| `local.externalSecret.credentialPath` | string  | `"/garage/home-infra/volsync-backups"` | OpenBao path for local S3 keys. |

#### 3. `remote` (Remote Node / Secondary Cluster)

Designed for cross-site replication to another homelab node:

| Parameter                     | Type    | Default        | Description                        |
| :---------------------------- | :------ | :------------- | :--------------------------------- |
| `remote.enabled`              | boolean | `false`        | Enable remote node backup.         |
| `remote.schedule`             | string  | `"0 10 * * 0"` | Runs weekly on Sunday at 10:00 AM. |
| `remote.restic.retain.weekly` | integer | `12`           | Retain 12 weekly snapshots.        |

---

## Examples

### 1. Standard Application PVC Backup (Backblaze B2)

The standard configuration deployed alongside stateful applications (such as [Audiobookshelf](../Applications/cl01tl/audiobookshelf.md) or [Paperless-ngx](../Applications/cl01tl/paperless-ngx.md):

```yaml
# values.yaml
pvcTarget: config

external:
    enabled: true
    schedule: '0 4 * * 0' # Weekly Sunday at 4:00 AM
    restic:
        copyMethod: Snapshot
        volumeSnapshotClassName: ceph-blockpool-snapshot
        storageClassName: ceph-block
        cacheCapacity: 2Gi
        retain:
            weekly: 8
            monthly: 6

prometheusRule:
    enabled: true
```

### 2. Multi-Tier Strategy (Local Daily + Offsite Weekly)

High-value PVC (such as [Gitea](../Applications/cl01tl/gitea.md) repositories or database data directories):

```yaml
# values.yaml
pvcTarget: data

# Tier 1: Fast daily local recovery
local:
    enabled: true
    schedule: '0 3 * * *' # Daily at 3:00 AM
    restic:
        copyMethod: Snapshot
        volumeSnapshotClassName: ceph-blockpool-snapshot
        storageClassName: ceph-block
        retain:
            daily: 14
            weekly: 4

# Tier 2: Cold offsite disaster recovery
external:
    enabled: true
    schedule: '0 5 * * 0' # Weekly on Sunday at 5:00 AM
    restic:
        copyMethod: Snapshot
        volumeSnapshotClassName: ceph-blockpool-snapshot
        storageClassName: ceph-block
        retain:
            weekly: 12
            monthly: 12
```

---

## Restoring from a Backup

To restore data onto a new PersistentVolumeClaim, create a VolSync `ReplicationDestination` CR referencing the same Restic repository and secret:

```yaml
apiVersion: volsync.backube/v1alpha1
kind: ReplicationDestination
metadata:
    name: data-restore
spec:
    trigger:
        manual: restore-2026-09-16
    restic:
        repository: data-backup-restic-secret
        destinationPVC: data
        copyMethod: Direct
        storageClassName: ceph-block
```

---

## Sources & References

- **Chart Repository:** [charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
- **VolSync Project:** [volsync.readthedocs.io](https://volsync.readthedocs.io)
- **VolSync Source Code:** [github.com/backube/volsync](https://github.com/backube/volsync)
- **Restic Backup:** [restic.net](https://restic.net)
