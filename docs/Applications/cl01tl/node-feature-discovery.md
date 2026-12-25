---
title: Node Feature Discovery
description: >-
    Node Feature Discovery is a Kubernetes add-on for detecting hardware features and system configuration.
icon: simple/kubernetes
---

<h1 align="center">Node Feature Discovery</h1>

<figure markdown="span">
  ![Node Feature Discovery](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes add-on for detecting hardware features and system configuration.</figcaption>
</figure>

</br>

## Notes

Node Feature Discovery (NFD) detects hardware features and system configuration flags across Kubernetes worker and control plane nodes, exposing capabilities as standard node labels, annotations, and extended resources.

Used in conjunction with `nodeAffinity`, `nodeSelector`, and other scheduling constraints to automatically route hardware-dependent workloads (such as GPU-accelerated transcoding or vectorized computing) to compatible nodes.

### Key Features

- **Hardware Feature Detection:** Automatically discovers CPU flags (e.g., AVX-512 extensions), system kernel configurations, and PCI/USB peripheral buses on Talos Linux nodes.
- **Custom Hardware Rules:** Custom matching rules detect Intel integrated graphics hardware (`vendor: 8086`, `class: 0300/0380/0302`), assigning the label `intel.feature.node.kubernetes.io/gpu: "true"` utilized by the [Intel Device Plugins Operator](./intel-device-plugin.md) and transcoding workloads.
- **Node Feature Group API:** Enables `NodeFeatureGroupAPI` feature gate for advanced feature labeling and declarative CRD-based node group targeting.
- **Garbage Collection:** Runs an automated GC controller (`nfd-gc`) to reconcile and prune obsolete node feature objects and labels when hardware or node topologies change.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `21m` CPU / `80Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `0.20.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/node-feature-discovery)
- **App Sources:**
    - [github.com/kubernetes-sigs/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery)
    - [console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery](https://console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery)
    - [github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
