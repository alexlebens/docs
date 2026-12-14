---
title: Rook Ceph
description: >-
    Rook is an open source cloud-native storage orchestrator for Kubernetes, providing the platform, framework, and support for Ceph storage to natively integrate with Kubernetes.
icon: simple/ceph
---

<h1 align="center">Rook Ceph</h1>

<figure markdown="span">
  ![Rook Ceph](/images/logos/ceph.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source cloud-native storage orchestrator for Kubernetes, providing the platform, framework, and support for Ceph storage to natively integrate with Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://ceph.alexlebens.dev/" class="md-button md-button--primary">Dashboard</a>
  <a href="https://grafana.alexlebens.dev/goto/afoyfejn6eneob?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://ceph.alexlebens.dev" class="md-button md-button--app">Ceph</a>
</div>

</br>

## Notes

Rook Ceph turns distributed local NVMe/SSD storage drives across cl01tl Talos Linux worker nodes into a fault-tolerant, self-healing software-defined storage cluster. It provisions persistent storage for all stateful workloads in Kubernetes via Ceph Block Devices (`ceph-block` / RBD) and Ceph Filesystems (`ceph-filesystem` / CephFS).

The cluster is managed declaratively by the Rook operator (scheduled on control-plane nodes), which orchestrates Ceph MONs, MGRs, OSDs, and CSI driver plugins.

### Key Features

- **Distributed Block & File Storage:** Provides dynamic volume provisioning for `ReadWriteOnce` block volumes (`ceph-block`) and `ReadWriteMany` shared filesystems (`ceph-filesystem`).
- **Storage CSI Snapshotting:** Native integration with [Snapshot Controller](./snapshot-controller.md) and [VolSync](./volsync.md) to generate point-in-time snapshots for off-site backups.
- **Ceph Management Dashboard:** Web administration interface protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar.
- **Observability:** Comprehensive telemetry scraped by Prometheus `ServiceMonitor` resources and visualized on dedicated Grafana Ceph dashboards.
- **High Availability:** Runs 3 Monitors across Raspberry Pi control-plane nodes, 3 OSDs across worker nodes, 2 MGRs, 2 active/standby CephFS MDS pods with `podAntiAffinity`, and 2-replica `rbd` and `cephfs` CSI controller plugins (`ceph-csi-drivers`) with `podAntiAffinity` and `minAvailable: 1` `PodDisruptionBudget`s.

## Deployed Resources

| Component              | Details                                               |
| ---------------------- | ----------------------------------------------------- |
| **Compute (Requests)** | `796m` CPU / `3.9Gi` Memory                           |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ceph.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard     |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.21.4`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/rook-ceph)
- **App Sources:**
    - [github.com/ceph/ceph-csi-operator](https://github.com/ceph/ceph-csi-operator)
    - [github.com/rook/rook](https://github.com/rook/rook)
    - [quay.io/repository/ceph/ceph?tab=tags](https://quay.io/repository/ceph/ceph?tab=tags)
    - [github.com/ceph/ceph-csi-operator/tree/main/deploy/charts/ceph-csi-drivers](https://github.com/ceph/ceph-csi-operator/tree/main/deploy/charts/ceph-csi-drivers)
    - [github.com/rook/rook/tree/master/deploy/charts/rook-ceph](https://github.com/rook/rook/tree/master/deploy/charts/rook-ceph)
    - [github.com/rook/rook/tree/master/deploy/charts/rook-ceph-cluster](https://github.com/rook/rook/tree/master/deploy/charts/rook-ceph-cluster)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
