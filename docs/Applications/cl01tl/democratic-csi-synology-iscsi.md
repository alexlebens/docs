---
title: Democratic CSI
description: >-
    Democratic CSI implements the CSI (container storage interface) spec providing storage for various container orchestration systems.
icon: material/harddisk
---

<h1 align="center">Democratic CSI</h1>

<figure markdown="span">
  ![Democratic CSI](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Implements the CSI (container storage interface) spec providing storage for various container orchestration systems.</figcaption>
</figure>

</br>

## Notes

Democratic CSI interfaces Kubernetes with the external Synology NAS over iSCSI to dynamically provision block storage volumes directly backed by Synology LUNs.

### Architecture & Storage Classes

- **`synology-iscsi-delete`:** Dynamically provisions ext4-formatted iSCSI LUNs on the Synology NAS with `reclaimPolicy: Delete`. Used for application data that can be re-provisioned or recreated.
- **`synology-iscsi-retain`:** Provisions iSCSI LUNs with `reclaimPolicy: Retain` to ensure persistent storage is preserved across claim deletions.
- **Immediate Binding & Expansion:** Both storage classes utilize `volumeBindingMode: Immediate` with volume expansion enabled (`allowVolumeExpansion: true`).

### Node Integration & Execution Strategy

- **Controller:** Runs as a 3-replica deployment providing CSI attacher, provisioner, resizer, and snapshotter sidecars.
- **Node DaemonSet:** Operates with privileged host access (`hostPID: true`) using the `nsenter` strategy (`ISCSIADM_HOST_STRATEGY: nsenter`) to invoke `/usr/local/sbin/iscsiadm` on the Talos Linux host nodes for iSCSI session management and login.
- **Configuration & Auth:** Synology DSM API credentials and portal target definitions are stored in OpenBao at `/cl01tl/democratic-csi-synology-iscsi/config` and injected via an `ExternalSecret` into `synology-iscsi-config`.

### Primary Use Cases

- **Large Block Storage:** Offloads high-capacity block workloads away from Ceph SSD pools and avoids NFS file-locking quirks.
- **Garage S3 Storage:** Backing storage provider for [Garage](./garage-operator.md) Cluster A.
- **OpenBao & Frigate:** Provides persistent block storage volumes for [OpenBao](./openbao.md) (100Gi) and [Frigate](./frigate.md) (500Gi).

## Deployed Resources

| Component              | Details                                                            |
| ---------------------- | ------------------------------------------------------------------ |
| **Compute (Requests)** | `5m` CPU / `140Mi` Memory                                          |
| **Storage Classes**    | `synology-iscsi-delete` (Delete), `synology-iscsi-retain` (Retain) |
| **Observability**      | Grafana Dashboard                                                  |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.9.5`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/democratic-csi-synology-iscsi)
- **App Sources:**
    - [github.com/democratic-csi/democratic-csi](https://github.com/democratic-csi/democratic-csi)
    - [github.com/democratic-csi/charts/tree/master/stable/democratic-csi](https://github.com/democratic-csi/charts/tree/master/stable/democratic-csi)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
