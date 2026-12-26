---
title: Node Feature Discovery
description: >-
    Node Feature Discovery is a Kubernetes add-on for detecting USB hardware features and system configuration on cl02tl Raspberry Pi nodes.
icon: simple/kubernetes
---

<h1 align="center">Node Feature Discovery</h1>

<figure markdown="span">
  ![Node Feature Discovery](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes add-on for detecting USB hardware features and system configuration on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

Node Feature Discovery (NFD) detects hardware features and peripheral buses across `cl02tl` Raspberry Pi 4 nodes, exposing capabilities as standard node labels, annotations, and extended resources.

Used in conjunction with `nodeAffinity`, `nodeSelector`, and other scheduling constraints to automatically route hardware-dependent workloads (such as `nut-server` and `mediamtx`) to the node where the target USB peripheral is physically attached.

### Key Features

- **ARM64 USB Bus Discovery:** Scans USB devices across classes `01` (Audio), `02` (Communications), `03` (HID), `0e` (Video), `ef`, `fe`, and `ff`, labeling nodes with `class`, `vendor`, and `device` identifiers. x86-specific `cpuid`, `DMI`, and Intel GPU rules from `cl01tl` are omitted.
- **Custom Hardware Rules:**
    - `eaton-ups`: Matches the Eaton 5PX 1500RT G2 UPS (`vendor: 0463`, `device: ffff`) and applies `eaton.feature.node.kubernetes.io/ups: "true"`.
    - `usb-audio`: Matches USB audio class devices (`class: 01`) and applies `usb.feature.node.kubernetes.io/audio: "true"`.
- **Node Feature Group API:** Enables `NodeFeatureGroupAPI` feature gate for declarative CRD-based node group targeting.
- **Garbage Collection:** Runs an automated GC controller (`nfd-gc`) to reconcile and prune obsolete node feature objects and labels when hardware or node topologies change.
- **Observability:** Enables upstream Prometheus `PodMonitor` metrics scraped by `cl02tl` [Alloy](./alloy.md) and remote-written to Thanos with `cluster="cl02tl"`.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `21m` CPU / `80Mi` Memory |
| **Observability**      | PodMonitor                |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.20.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/node-feature-discovery)
- **App Sources:**
    - [github.com/kubernetes-sigs/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery)
    - [console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery](https://console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery)
    - [github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
