---
title: Descheduler
description: >-
    Descheduler, based on its policy, finds pods that can be moved and evicts them.
icon: material/wrench-clock
---

<h1 align="center">Descheduler</h1>

<figure markdown="span">
  ![Descheduler](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Based on its policy, finds pods that can be moved and evicts them.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyeob70fqiof?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Descheduler continuously evaluates running workloads in the cluster to identify and evict pods that no longer satisfy optimal scheduling criteria or have become imbalanced across worker nodes over time.

### Descheduling & Balancing Policy

The descheduler runs as a long-running deployment utilizing the `default` profile with dual operational plugin pipelines:

- **Topology & Workload Balancing (`balance`)**:
    - `RemoveDuplicates`: Ensures nodes do not run multiple pods belonging to the same replica set or replication controller when other nodes have capacity.
    - `RemovePodsViolatingTopologySpreadConstraint`: Identifies and evicts pods that violate zone or hostname topology spread constraints after node membership or workload scale events change.
    - `LowNodeUtilization`: Rebalances workloads based on actual utilization thresholds (warning thresholds at 60% CPU / 60% Memory / 60% Pods, target thresholds at 90% CPU / 70% Memory / 80% Pods) to prevent hotspotting.
- **Affinity & Taint Enforcement (`deschedule`)**:
    - `RemovePodsViolatingNodeTaints`: Evicts pods running on nodes with newly applied `NoSchedule` taints.
    - `RemovePodsViolatingNodeAffinity`: Enforces `requiredDuringSchedulingIgnoredDuringExecution` affinity rules when node labels change.
    - `RemovePodsViolatingInterPodAntiAffinity`: Evicts pods violating inter-pod anti-affinity rules introduced by subsequent deployments.

### Safety Guardrails (`DefaultEvictor`)

To prevent accidental application outages or cluster storage disruption during rebalancing:

- **Stateful Workload Protection (`ignorePvcPods: true`)**: Pods with attached PersistentVolumeClaims (such as database instances or storage-backed services) are strictly ignored and never evicted by the descheduler.
- **Local Storage Isolation (`evictLocalStoragePods: false`)**: Pods using `emptyDir` or local storage mounts are preserved to prevent ephemeral data loss.
- **DaemonSet Exemption (`evictDaemonSetPods: false`)**: Node daemonsets (Cilium, Rook-Ceph, Promtail, node exporters) are immune from eviction.
- **Reboot & Rolling Upgrade Tolerance (`maxNoOfPodsToEvictPerNode: 5`)**: Caps evictions at 5 pods per node per cycle to prevent eviction storms and Cilium endpoint rate-limiting during node maintenance, rollouts, or Talos upgrades.

### Security & Hardening

- **Runtime Default Seccomp**: Both `podSecurityContext` and container `securityContext` enforce `seccompProfile: { type: RuntimeDefault }`.
- **Restricted Container Capabilities**: Pod security context explicitly drops all Linux capabilities (`drop: [ALL]`), disables privilege escalation (`allowPrivilegeEscalation: false`), and locks the container root filesystem to read-only (`readOnlyRootFilesystem: true`).

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `5m` CPU / `70Mi` Memory          |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.37.0`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/descheduler)
- **App Sources:**
    - [github.com/kubernetes-sigs/descheduler](https://github.com/kubernetes-sigs/descheduler)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fdescheduler%2Fdescheduler](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fdescheduler%2Fdescheduler)
    - [github.com/kubernetes-sigs/descheduler/tree/master/charts/descheduler](https://github.com/kubernetes-sigs/descheduler/tree/master/charts/descheduler)
    - [gitlab.alexlebens.dev/homelab/helm-charts/-/tree/main/charts/common-helpers](https://gitlab.alexlebens.dev/homelab/helm-charts/-/tree/main/charts/common-helpers)
