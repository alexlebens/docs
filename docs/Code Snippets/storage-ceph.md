---
title: Storage & Ceph
icon: simple/ceph
---

# Storage & Ceph Snippets

Commands and PromQL queries for managing Rook-Ceph, Ceph CSI drivers, and Kubernetes storage volumes.

---

## Rook-Ceph Diagnostics

### Exec into Rook-Ceph Toolbox

Launch or enter the Rook toolbox pod to run native `ceph` CLI commands:

```bash title="Enter Rook-Ceph Toolbox"
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- bash
```

### Cluster Status & Health Summary

```bash title="Ceph Status & Health"
# Run inside toolbox or via exec:
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- ceph status
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- ceph health detail
```

### OSD Tree and Status

View all OSDs, their host mappings, status (up/in), and weight:

```bash title="Check OSD Status"
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- ceph osd tree
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- ceph osd status
```

### Pool Capacity & Utilization

```bash title="Pool Space Breakdown"
kubectl -n rook-ceph exec -it deploy/rook-ceph-tools -- ceph df
```

---

## Ceph Volume Metrics (PromQL)

### Top 10 Ceph PVCs by Used Disk Space

```promql title="Top 10 Ceph PVCs by Used Bytes"
topk(10,
  kubelet_volume_stats_used_bytes
  * on (namespace, persistentvolumeclaim) group_left(storageclass)
    kube_persistentvolumeclaim_info{storageclass=~"ceph-.*"}
)
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=topk(10%2C%20kubelet_volume_stats_used_bytes%20*%20on%20(namespace%2C%20persistentvolumeclaim)%20group_left(storageclass)%20kube_persistentvolumeclaim_info%7Bstorageclass%3D~%22ceph-.*%22%7D)&g0.tab=1>){:target="\_blank"}

### Ceph Cluster Raw Used Percentage

```promql title="Ceph Cluster Raw Storage Utilization"
100 * (ceph_cluster_total_used_raw_bytes / ceph_cluster_total_bytes)
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=100%20*%20(ceph_cluster_total_used_raw_bytes%20%2F%20ceph_cluster_total_bytes)&g0.tab=1>){:target="\_blank"}

### Degraded or Misplaced Placement Groups

```promql title="Unhealthy Placement Groups"
ceph_pg_degraded + ceph_pg_misplaced + ceph_pg_inconsistent > 0
```

[:simple-prometheus: Open query in Prometheus](https://prometheus.alexlebens.dev/graph?g0.expr=ceph_pg_degraded%20%2B%20ceph_pg_misplaced%20%2B%20ceph_pg_inconsistent%20%3E%200&g0.tab=1){:target="\_blank"}

---

## Troubleshooting Volumes & CSI

### Check Ceph CSI Driver Provisioner Logs

```bash title="RBD Provisioner Logs"
kubectl logs -n rook-ceph -l app=csi-rbdplugin-provisioner -c csi-provisioner --tail=100 -f
```

```bash title="CephFS Provisioner Logs"
kubectl logs -n rook-ceph -l app=csi-cephfsplugin-provisioner -c csi-provisioner --tail=100 -f
```

### Inspect VolumeAttachment for a Stuck Volume

Find attachments holding onto a node when a volume fails to detach:

```bash title="List VolumeAttachments"
kubectl get volumeattachment
```

```bash title="Describe VolumeAttachment"
kubectl describe volumeattachment <attachment-id>
```

### Remove Finalizers from Stuck PVC

> [!WARNING]
> Only remove finalizers if the underlying storage has already been cleaned up or you are deliberately forcing removal.

```bash title="Force-remove PVC Finalizer"
kubectl patch pvc <pvc-name> -n <namespace> -p '{"metadata":{"finalizers":null}}'
```

### Clean and Purge Orphaned RBD Snapshots and Images

When persistent volumes are deleted in Kubernetes but their underlying Ceph RBD images or snapshots remain orphaned, they can be cleaned up using the [`find-orphaned-rbd-images`](https://github.com/reefland/find-orphaned-rbd-images) script together with a purge loop executed inside the Rook-Ceph toolbox.

> [!CAUTION]
> This permanently removes snapshots and deletes RBD images from `ceph-blockpool`. Always verify that no active workloads or PVCs depend on these volumes before deleting.

1. **Collect list of orphaned volumes:**

    ```bash title="Find orphaned CSI images"
    ./find_orphan_rbd_images.sh -a | grep ^csi | grep -o '^\S*' > list
    ```

2. **Purge snapshots and delete images inside the toolbox pod:**

    ```bash title="Purge children, snapshots, and delete parent RBD images"
    while read -r l; do
      rbd -p ceph-blockpool children --image "$l" | cut -c 16- > children
      while read -r p; do
        rbd -p ceph-blockpool snap purge "$p"
        rbd -p ceph-blockpool rm "$p"
      done < children
      rbd -p ceph-blockpool rm "$l"
      rm -f children
    done < list
    ```
