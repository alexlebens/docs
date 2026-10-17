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

Background service that adds labels to nodes based on detected hardware features. Used in conjunction with nodeAffinity and other scheduling configuration to assign pods to the capable nodes.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `12m` CPU / `60Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.20.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/node-feature-discovery)
- **App Sources:**
    - [github.com/kubernetes-sigs/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery)
    - [console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery](https://console.cloud.google.com/artifacts/docker/k8s-staging-nfd/us/gcr.io/node-feature-discovery)
    - [github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery/tree/master/deployment/helm/node-feature-discovery)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
