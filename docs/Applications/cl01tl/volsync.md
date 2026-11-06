---
title: VolSync
description: >-
    VolSync asynchronously replicates Kubernetes persistent volumes between clusters using either rsync or rclone. It also supports creating backups of persistent volumes via restic.
icon: material/folder-sync
---

<h1 align="center">VolSync</h1>

<figure markdown="span">
  ![VolSync](/images/logos/volsync.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Asynchronously replicates Kubernetes persistent volumes between clusters using either rsync or rclone. It also supports creating backups of persistent volumes via restic.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyfzvybn8xsa?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

VolSync is a Kubernetes operator that asynchronously replicates and backs up persistent volumes (PVCs) across multi-tier storage repositories using Restic.

### Key Features

- **Multi-Tier PVC Replication:** Replicates volume snapshots to Tier A (local Garage S3 on `ps02sn`), Tier C (remote Garage on `ps10rp`), and Tier D (offsite Backblaze B2).
- **Restic Snapshots:** Automates point-in-time incremental snapshots, pruning, and deduplication for stateful application volumes.
- **Standardized Target Subchart:** Integrated across application charts via the `volsync-target` subchart defining declarative `ReplicationSource` resources and scheduling.
- **Observability:** Telemetry scraped by Prometheus via `ServiceMonitor` and visualized on dedicated Grafana replication dashboards.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `100m` CPU / `64Mi` Memory        |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.17.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/volsync)
- **App Sources:**
    - [github.com/backube/volsync](https://github.com/backube/volsync)
    - [quay.io/repository/backube/volsync?tab=tags](https://quay.io/repository/backube/volsync?tab=tags)
    - [github.com/backube/volsync/tree/main/helm/volsync](https://github.com/backube/volsync/tree/main/helm/volsync)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
