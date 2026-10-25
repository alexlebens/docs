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

Snapshots are point in time "pictures" of storage volumes. They are not the same as backups, they are just the state of the volume at a given moment. This is very useful for creating backups as the file system in a snapshot will not be modified by the application at that moment and creating an inconsistent state.

[Rook Ceph](./rook-ceph) supports snapshots and is used by [Volsync](./volsync) for creating backups.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `40Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `vv8.7.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/snapshot-controller)
- **App Sources:**
    - [github.com/kubernetes-csi/external-snapshotter](https://github.com/kubernetes-csi/external-snapshotter)
    - [github.com/piraeusdatastore/helm-charts/tree/main/charts/snapshot-controller](https://github.com/piraeusdatastore/helm-charts/tree/main/charts/snapshot-controller)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
