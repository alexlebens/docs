---
title: Kubernetes
icon: simple/kubernetes
---

# Kubernetes Snippets

Quick-reference commands and PromQL queries for cluster troubleshooting, volume tracking, and workload diagnostics.

---

## Storage & Volumes

### Top 10 Ceph PVCs by Used Space

Find the top 10 PersistentVolumeClaims using the most storage backed by Ceph storage classes (`ceph-*`):

```promql title="Ceph PVC Used Bytes (Top 10)"
topk(10,
  kubelet_volume_stats_used_bytes
  * on (namespace, persistentvolumeclaim) group_left(storageclass)
    kube_persistentvolumeclaim_info{storageclass=~"ceph-.*"}
)
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=topk(10%2C%20kubelet_volume_stats_used_bytes%20*%20on%20(namespace%2C%20persistentvolumeclaim)%20group_left(storageclass)%20kube_persistentvolumeclaim_info%7Bstorageclass%3D~%22ceph-.*%22%7D)&g0.tab=1>){:target="\_blank"}

### PVC Usage Percentage

Calculate the percentage of capacity used across all mounted volumes:

```promql title="PVC Usage Percentage"
100 * (
  kubelet_volume_stats_used_bytes
  /
  kubelet_volume_stats_capacity_bytes
)
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=100%20*%20(kubelet_volume_stats_used_bytes%20%2F%20kubelet_volume_stats_capacity_bytes)&g0.tab=1>){:target="\_blank"}

### List All PVCs with Capacity and StorageClass

```bash title="List PVCs sorted by storage capacity"
kubectl get pvc -A -o custom-columns='NAMESPACE:.metadata.namespace,NAME:.metadata.name,STATUS:.status.phase,CAPACITY:.status.capacity.storage,STORAGECLASS:.spec.storageClassName' --sort-by='.status.capacity.storage'
```

---

## Pod Troubleshooting

### Find Pods with High Restart Counts

Identifies unstable or crashing pods across the entire cluster:

```bash title="Find pods sorted by restart count"
kubectl get pods -A --sort-by='.status.containerStatuses[0].restartCount'
```

```promql title="Pod Restarts in Last 1 Hour"
topk(10, sum by (namespace, pod) (increase(kube_pod_container_status_restarts_total[1h])) > 0)
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=topk(10%2C%20sum%20by%20(namespace%2C%20pod)%20(increase(kube_pod_container_status_restarts_total%5B1h%5D))%20%3E%200)&g0.tab=1>){:target="\_blank"}

### Delete Evicted, Completed, or Failed Pods

Clean up stale pods cluttering namespace listings:

```bash title="Delete non-running pods"
kubectl get pods -A --field-selector 'status.phase!=Running,status.phase!=Pending' -o json | \
  jq -r '.items[] | "kubectl delete pod \(.metadata.name) -n \(.metadata.namespace)"' | sh
```

### Launch Temporary Debug / Curl Pod

Spin up an ephemeral network debugging pod with `curl` and network tools:

```bash title="Ephemeral curl pod"
kubectl run net-debug --rm -it --image=curlimages/curl --restart=Never -- sh
```

### Decode All Keys in a Secret

Quickly view all decrypted key-value pairs from any Secret:

```bash title="Decode Kubernetes Secret"
kubectl get secret <secret-name> -n <namespace> -o json | \
  jq -r '.data | to_entries[] | "\(.key): \(.value | @base64d)"'
```

### List All Unique Container Images

Extract and list all unique container images running in a namespace or across the entire cluster:

```bash title="List unique container images"
# In a specific namespace:
kubectl get pods -n <namespace> -o jsonpath="{.items[*].spec.containers[*].image}" | tr -s '[[:space:]]' '\n' | sort | uniq

# Across the entire cluster:
kubectl get pods -A -o jsonpath="{.items[*].spec.containers[*].image}" | tr -s '[[:space:]]' '\n' | sort | uniq
```

---

## Node & Resource Metrics

### Top Pods by CPU Usage

```promql title="Top 10 Pods by CPU Usage"
topk(10, sum by (namespace, pod) (rate(container_cpu_usage_seconds_total{container!=""}[5m])))
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=topk(10%2C%20sum%20by%20(namespace%2C%20pod)%20(rate(container_cpu_usage_seconds_total%7Bcontainer!%3D%22%22%7D%5B5m%5D)))&g0.tab=1>){:target="\_blank"}

### Top Pods by Memory (Working Set)

```promql title="Top 10 Pods by Memory Working Set"
topk(10, sum by (namespace, pod) (container_memory_working_set_bytes{container!=""}))
```

[:simple-prometheus: Open query in Prometheus](<https://prometheus.alexlebens.dev/graph?g0.expr=topk(10%2C%20sum%20by%20(namespace%2C%20pod)%20(container_memory_working_set_bytes%7Bcontainer!%3D%22%22%7D))&g0.tab=1>){:target="\_blank"}

### Node Resource Allocation Summary

View requested vs allocatable CPU and memory per node:

```bash title="Node Allocations"
kubectl describe nodes | grep -A 7 "Allocated resources:"
```
