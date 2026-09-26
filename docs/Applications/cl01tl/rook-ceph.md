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

Clustered storage that runs on the SSDs in cluster to provide durable and reliable block and file system volumes.

Runs [Ceph](https://ceph.io/en/) underneath and managed by Rook pods.

Ensure this system is healthy before any upgrades and restarts.

One of the main pressures to increase node count is to expand host and disk count of this cluster for more space as well as durability during node outages. Right now prioritizing migrating the control plan to something like N150 based mini PCs that have extra storage in them.

## Deployed Resources

| Component              | Details                                               |
| ---------------------- | ----------------------------------------------------- |
| **Compute (Requests)** | `211m` CPU / `202Mi` Memory                           |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ceph.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard     |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.20.7`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/rook-ceph)
- **App Sources:**
    - [github.com/ceph/ceph-csi-operator](https://github.com/ceph/ceph-csi-operator)
    - [github.com/rook/rook](https://github.com/rook/rook)
    - [quay.io/repository/ceph/ceph?tab=tags](https://quay.io/repository/ceph/ceph?tab=tags)
    - [github.com/ceph/ceph-csi-operator/tree/main/deploy/charts/ceph-csi-drivers](https://github.com/ceph/ceph-csi-operator/tree/main/deploy/charts/ceph-csi-drivers)
    - [github.com/rook/rook/tree/master/deploy/charts/rook-ceph](https://github.com/rook/rook/tree/master/deploy/charts/rook-ceph)
    - [github.com/rook/rook/tree/master/deploy/charts/rook-ceph-cluster](https://github.com/rook/rook/tree/master/deploy/charts/rook-ceph-cluster)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
