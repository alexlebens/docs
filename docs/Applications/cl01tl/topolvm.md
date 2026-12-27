---
title: TopoLVM
description: >-
    Capacity-aware local LVM CSI storage provisioner with thin provisioning and snapshot support
icon: simple/kubernetes
---

<h1 align="center">TopoLVM</h1>

<figure markdown="span">
  ![TopoLVM](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Capacity-aware local LVM CSI storage provisioner with thin provisioning and snapshot support.</figcaption>
</figure>

</br>

## Notes

TopoLVM provides dynamic, capacity-aware local block storage on Talos NVMe drives using LVM2 thin provisioning. It replaces Local Path Provisioner with true CSI semantics—including volume expansion, CSI snapshots, storage capacity tracking, and overprovisioning.

Underlying `topolvm-vg` volume groups are provisioned declaratively via the `topolvm-node` Talos patch (`talos/patches/topolvm-node.yaml`), which allocates a raw partition (`r-topolvm-raw`) and loads the `dm_thin_pool` kernel module. On startup, the `lvmd` DaemonSet's `init-thin-pool` init container creates the `thin-pool` LV inside `topolvm-vg` if it does not already exist.

### Key Features

- **LVM Thin Provisioning:** Uses device class `ssd` backed by `topolvm-vg/thin-pool` (`overprovision-ratio: 10.0`, `spare-gb: 10`).
- **StorageClass `local-storage`:** XFS filesystem, `WaitForFirstConsumer` binding mode, `allowVolumeExpansion: true`, and `isDefaultClass: false` (Ceph `ceph-block` remains the cluster default StorageClass).
- **Native Capacity Tracking:** Uses Kubernetes `CSIStorageCapacity` (`controller.storageCapacityTracking.enabled: true`) instead of a custom scheduler extender.
- **CSI Snapshots Enabled:** Integrated with `snapshot-controller` (`snapshot.enabled: true`) for local volume snapshots and backup workflows.
- **Node Selection:** `lvmd` and `topolvm-node` DaemonSets run exclusively on nodes labeled `topolvm-node=topolvm-node` (all 5 `cl01tl` nodes: `talos-8k1-aii`, `talos-wm8-yv6`, `talos-epi-gqb`, `talos-cp0-5ig`, and `talos-v3c-hef`).
- **Observability:** Prometheus PodMonitors are enabled for `topolvm-node`, `topolvm-lvmd`, and `topolvm-controller`, with a declarative `TopoLVM` Grafana dashboard provisioned in the `storage` folder (Cluster Overview and repeating per-node thin-pool Used/Free/Total, metadata %, overprovisioned available, and VG capacity sections).

## Deployed Resources

| Component               | Details                                               |
| ----------------------- | ----------------------------------------------------- |
| **Namespace**           | `topolvm` (`privileged`, `topolvm.io/webhook=ignore`) |
| **StorageClass**        | `local-storage` (`xfs`, `WaitForFirstConsumer`)       |
| **Controller Replicas** | `2` (with `CSIStorageCapacity` tracking)              |
| **Compute (Requests)**  | `10m` CPU / `32Mi`–`64Mi` Memory per container        |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `0.43.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/topolvm)
- **App Sources:**
    - [github.com/topolvm/topolvm](https://github.com/topolvm/topolvm)
    - [github.com/topolvm/topolvm/tree/main/charts/topolvm](https://github.com/topolvm/topolvm/tree/main/charts/topolvm)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
