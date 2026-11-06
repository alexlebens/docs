---
title: Snapshot Controller
description: >-
    Sidecar container that watches Kubernetes Snapshot CRD objects and triggers CreateSnapshot/DeleteSnapshot against a CSI endpoint.
icon: simple/kubernetes
---

<h1 align="center">Snapshot Controller</h1>

<figure markdown="span">
  ![Snapshot Controller](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Sidecar container that watches Kubernetes Snapshot CRD objects and triggers CreateSnapshot/DeleteSnapshot against a CSI endpoint.</figcaption>
</figure>

</br>

## Notes

Snapshots capture atomic, point-in-time states of persistent block and filesystem storage volumes without taking workloads offline. In Kubernetes, the external snapshotter controller monitors snapshot CustomResourceDefinitions (`VolumeSnapshot`, `VolumeSnapshotContent`, `VolumeSnapshotClass`) and orchestrates storage volume snapshots with compatible CSI drivers.

Within the homelab storage architecture, [Rook Ceph](./rook-ceph.md) provides CSI snapshot support for CephBlockPool (RBD) and CephFilesystem (CephFS) volumes, which in turn are leveraged by [VolSync](./volsync.md) to generate crash-consistent local and remote backup archives.

### Key Features

- **CSI Volume Snapshots:** Watches Kubernetes `VolumeSnapshot` objects and calls CSI `CreateSnapshot`/`DeleteSnapshot` RPCs against backend storage plugins.
- **VolSync Integration:** Acts as the underlying snapshot engine allowing [VolSync](./volsync.md) restic and rsync movers to back up live persistent volumes safely.
- **High Availability & Election:** Deployed across multiple replicas with active leader election to ensure continuous snapshot reconciliation.
- **Observability:** Metrics scraped via Prometheus `ServiceMonitor` for controller reconciliation rates and snapshot operations.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `40Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v8.7.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/snapshot-controller)
- **App Sources:**
    - [github.com/kubernetes-csi/external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter)
    - [github.com/piraeusdatastore/helm-charts/tree/main/charts/snapshot-controller](https://github.com/piraeusdatastore/helm-charts/tree/main/charts/snapshot-controller)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
