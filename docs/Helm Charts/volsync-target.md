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

### Global & Operational Settings

| Parameter                                 | Type    | Default    | Description                                                                     |
| :---------------------------------------- | :------ | :--------- | :------------------------------------------------------------------------------ |
| `pvcTarget`                               | string  | `"data"`   | Name of the target PersistentVolumeClaim to back up.                            |
| `nameOverride`                            | string  | `""`       | Name override. Defaults to `<pvcTarget>-backup`.                                |
| `kubernetesClusterName`                   | string  | `"cl01tl"` | Source cluster identifier included in backup metadata.                          |
| `paused`                                  | boolean | `false`    | Pause all backups globally across all tiers without deleting resources.         |
| `manual`                                  | string  | `""`       | Trigger ad-hoc backup across all tiers by setting an arbitrary token.           |
| `unlock`                                  | string  | `""`       | Global unlock token to clear stale restic locks across all tiers.               |
| `moverSecurityContext`                    | object  | `{}`       | Global security context applied to restic mover pods.                           |
| `prometheusRule.enabled`                  | boolean | `true`     | Deploy Prometheus alerts for replication failures and delayed syncs.            |
| `prometheusRule.backupDelayed.enabled`    | boolean | `true`     | Enable `VolSyncBackupDelayed` alerts automatically tuned to each tier's cron.   |
| `prometheusRule.backupDelayed.maxSyncLag` | string  | `""`       | Global override for max sync lag threshold in seconds (auto-computed if empty). |

### Destination Tiers

The chart provides four preconfigured destination tiers corresponding to the homelab storage topology:

#### Common Tier Configuration Options

Every tier (`a`, `b`, `c`, `d`) supports the following common operational and tuning parameters:

| Parameter                             | Type    | Default | Description                                                                  |
| :------------------------------------ | :------ | :------ | :--------------------------------------------------------------------------- |
| `<tier>.enabled`                      | boolean | -       | Enable or disable this replication tier.                                     |
| `<tier>.schedule`                     | string  | -       | 5-field cron expression for backup trigger.                                  |
| `<tier>.paused`                       | boolean | `false` | Pause backups for this tier without modifying resources.                     |
| `<tier>.manual`                       | string  | `""`    | Trigger an ad-hoc sync for this tier by setting an arbitrary token.          |
| `<tier>.maxSyncLag`                   | string  | `""`    | Override max sync lag alert threshold in seconds (auto-computed from cron).  |
| `<tier>.moverSecurityContext`         | object  | `{}`    | Tier-specific security context override for mover pods.                      |
| `<tier>.restic.unlock`                | string  | `""`    | Unlock token to clear stale restic repository locks.                         |
| `<tier>.restic.cacheCapacity`         | string  | `"1Gi"` | Size of the persistent volume used for restic metadata cache.                |
| `<tier>.restic.cacheStorageClassName` | string  | `""`    | StorageClass for restic cache (e.g. `openebs-hostpath` for fast local NVMe). |
| `<tier>.restic.cacheAccessModes`      | list    | `[]`    | Access modes for the cache PVC.                                              |

#### 1. `d` (Tier D: Backblaze B2 - Offsite DR)

Enabled by default (`d.enabled: true`):

| Parameter                          | Type    | Default                     | Description                                                                                |
| :--------------------------------- | :------ | :-------------------------- | :----------------------------------------------------------------------------------------- |
| `d.schedule`                       | string  | `"0 9 * * 0"`               | Runs weekly on Sunday at 9:00 AM.                                                          |
| `d.restic.copyMethod`              | string  | `"Snapshot"`                | Snapshot method (`Snapshot`, `Direct`, `Clone`).                                           |
| `d.restic.storageClassName`        | string  | `"ceph-block"`              | StorageClass used for temporary mover pods.                                                |
| `d.restic.volumeSnapshotClassName` | string  | `"ceph-blockpool-snapshot"` | CSI snapshot class.                                                                        |
| `d.restic.retain.weekly`           | integer | `6`                         | Keep 6 weekly snapshots.                                                                   |
| `d.restic.pruneIntervalDays`       | integer | `34`                        | Reclaim storage by purging unreferenced blocks every 34 days.                              |
| `d.externalSecret.enabled`         | boolean | `true`                      | Fetch credentials (`/s3/d/keys/volsync-backups`) and config (`/s3/d/config`) from OpenBao. |

#### 2. `a` (Tier A: Synology NAS Garage S3)

Designed for fast local restores:

| Parameter                  | Type    | Default       | Description                                                                                |
| :------------------------- | :------ | :------------ | :----------------------------------------------------------------------------------------- |
| `a.enabled`                | boolean | `false`       | Enable daily local S3 backup.                                                              |
| `a.schedule`               | string  | `"0 8 * * *"` | Runs daily at 8:00 AM.                                                                     |
| `a.restic.retain.daily`    | integer | `7`           | Retain 7 daily snapshots.                                                                  |
| `a.restic.retain.weekly`   | integer | `4`           | Retain 4 weekly snapshots.                                                                 |
| `a.externalSecret.enabled` | boolean | `true`        | Fetch credentials (`/s3/a/keys/volsync-backups`) and config (`/s3/a/config`) from OpenBao. |

#### 3. `b` (Tier B: In-Cluster Talos Garage S3)

Designed for fast in-cluster recovery:

| Parameter                  | Type    | Default       | Description                                                                                |
| :------------------------- | :------ | :------------ | :----------------------------------------------------------------------------------------- |
| `b.enabled`                | boolean | `false`       | Enable in-cluster S3 backup.                                                               |
| `b.schedule`               | string  | `"0 7 * * *"` | Runs daily at 7:00 AM.                                                                     |
| `b.restic.retain.daily`    | integer | `7`           | Retain 7 daily snapshots.                                                                  |
| `b.externalSecret.enabled` | boolean | `true`        | Fetch credentials (`/s3/b/keys/volsync-backups`) and config (`/s3/b/config`) from OpenBao. |

#### 4. `c` (Tier C: Remote Raspberry Pi Garage S3)

Designed for cross-site replication to another homelab node:

| Parameter                  | Type    | Default        | Description                                                                                |
| :------------------------- | :------ | :------------- | :----------------------------------------------------------------------------------------- |
| `c.enabled`                | boolean | `false`        | Enable remote node backup.                                                                 |
| `c.schedule`               | string  | `"0 10 * * 0"` | Runs weekly on Sunday at 10:00 AM.                                                         |
| `c.restic.retain.weekly`   | integer | `4`            | Retain 4 weekly snapshots.                                                                 |
| `c.restic.retain.weekly`   | integer | `4`            | Retain 4 weekly snapshots.                                                                 |
| `c.externalSecret.enabled` | boolean | `true`         | Fetch credentials (`/s3/c/keys/volsync-backups`) and config (`/s3/c/config`) from OpenBao. |

---

## Examples

### 1. Standard Application PVC Backup (Backblaze B2)

The standard configuration deployed alongside stateful applications:

```yaml
# values.yaml
pvcTarget: config

d:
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

High-value PVC (such as Gitea repositories or database data directories):

```yaml
# values.yaml
pvcTarget: data

# Tier A: Fast daily local recovery on Synology NAS
a:
    enabled: true
    schedule: '0 3 * * *' # Daily at 3:00 AM
    restic:
        copyMethod: Snapshot
        volumeSnapshotClassName: ceph-blockpool-snapshot
        storageClassName: ceph-block
        retain:
            daily: 14
            weekly: 4

# Tier D: Cold offsite disaster recovery on Backblaze B2
d:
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

### Restore via GitOps (`ReplicationDestination`)

Each enabled tier can render a `ReplicationDestination` that restores from that tier's Restic repository. Shared defaults live under the top-level `restore` key and can be overridden per tier under `<tier>.restore`.

```yaml
# values.yaml
pvcTarget: data

a:
    enabled: true
    restore:
        enabled: true
        manual: restore-2026-11-08 # change the token to run another restore
```

| Parameter                  | Default      | Description                                                       |
| :------------------------- | :----------- | :---------------------------------------------------------------- |
| `<tier>.restore.enabled`   | `false`      | Render the `ReplicationDestination` for this tier.                |
| `<tier>.restore.manual`    | `""`         | Required trigger token; change it to re-run the restore.          |
| `restore.destinationPVC`   | `pvcTarget`  | PVC to restore into.                                              |
| `restore.copyMethod`       | `Direct`     | `Direct` or `Snapshot`.                                           |
| `restore.restoreAsOf`      | `""`         | Restore the latest snapshot at or before this RFC-3339 timestamp. |
| `restore.previous`         | `""`         | Skip this many snapshots back.                                    |
| `restore.storageClassName` | `ceph-block` | Storage class for the destination volume.                         |

Any `restore.*` key can also be set under `<tier>.restore`. Disable (or pause) the matching backup source while restoring into a live PVC.

---

## Repairing a Restic Repository

Set `<tier>.repair.enabled` and change `<tier>.repair.token` to run a one-off Kubernetes `Job` that executes restic against that tier's remote repository, using the tier's repository secret. The token is part of the Job name, so changing it creates a new Job; finished Jobs are removed after `repair.ttlSecondsAfterFinished`.

```yaml
a:
    enabled: true
    repair:
        enabled: true
        token: 2026-11-08
        repairSnapshots: false
        readDataSubset: 10%
```

| Parameter                   | Default                                                | Description                                                                    |
| :-------------------------- | :----------------------------------------------------- | :----------------------------------------------------------------------------- |
| `repair.image.repository`   | `docker.io/restic/restic`                              | Image running restic.                                                          |
| `repair.image.tag`          | `0.19.1`                                               | Image tag.                                                                     |
| `repair.unlock`             | `true`                                                 | Run `restic unlock`.                                                           |
| `repair.repairIndex`        | `true`                                                 | Run `restic repair index`.                                                     |
| `repair.repairSnapshots`    | `false`                                                | Run `restic repair snapshots --forget` (rewrites damaged snapshots).           |
| `repair.check`              | `true`                                                 | Run `restic check` afterwards.                                                 |
| `repair.readDataSubset`     | `""`                                                   | `--read-data-subset` value for the check (e.g. `10%`).                         |
| `repair.podSecurityContext` | non-root `65532`, `RuntimeDefault` seccomp             | Pod security context for the repair Job.                                       |
| `repair.securityContext`    | no privilege escalation, read-only root FS, drop `ALL` | Container security context; restic uses an `emptyDir` at `/tmp` for its cache. |
| `repair.resources`          | requests `50m` CPU / `128Mi` memory                    | Repair Job resource requests.                                                  |
| `repair.extraArgs`          | `[]`                                                   | Extra args appended to each restic command.                                    |

Shared `repair.*` keys can be overridden per tier under `<tier>.repair`.

---

## Testing

The chart ships `helm-unittest` suites in `charts/volsync-target/tests/` and a `ci/all-tiers-values.yaml` scenario that enables every tier with restore and repair. A `values.schema.json` validates value types. Run them with `mise run check-chart volsync-target` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
- **VolSync Project:** [volsync.readthedocs.io](https://volsync.readthedocs.io)
- **VolSync Source Code:** [github.com/backube/volsync](https://github.com/backube/volsync)
- **Restic Backup:** [restic.net](https://restic.net)
