---
title: Eraser
description: >-
    Eraser helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.
icon: simple/eraser
---

<h1 align="center">Eraser</h1>

<figure markdown="span">
  ![Eraser](/images/logos/eraser.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.</figcaption>
</figure>

</br>

## Notes

Eraser automatically cleans up non-running and unreferenced container images from all Kubernetes nodes in the cluster on a scheduled interval.

### Key Architecture & Features

- **Automated Node Pruning:** Schedules non-running image scanning and cleanup across all cluster nodes every 4 hours (`scheduling.repeatInterval: 4h`, `beginImmediately: true`) using an `ImageList` resource targeting all non-running images (`*`).
- **Collector & Remover Architecture:** Uses dedicated collector and remover DaemonSet components with direct node container runtime access (`/run/containerd/containerd.sock` CRI socket) to discover and prune orphaned container layers.
- **Harbor Pull-Through Cache Integration:** Because purging unreferenced images may cause cache-miss pulls on new pod creation, [Harbor](./harbor/) serves as a local pull-through cache to keep subsequent image pulls fast and local.
- **Privileged Pod Security Standard:** The namespace is labelled with `pod-security.kubernetes.io/enforce: privileged` to permit the collector and remover pods to interact with the underlying host container runtime sockets.
- **Observability:** Metrics exposed at `:8080` and scraped into Prometheus via a dedicated `ServiceMonitor`.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory |
| **Observability**      | ServiceMonitor           |
| **Image Cleanup**      | ImageList (`imagelist`)  |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.4.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/eraser)
- **App Sources:**
    - [github.com/eraser-dev/eraser](https://github.com/eraser-dev/eraser)
    - [github.com/eraser-dev/eraser/pkgs/container/eraser-manager](https://github.com/eraser-dev/eraser/pkgs/container/eraser-manager)
    - [github.com/eraser-dev/eraser/tree/main/charts/eraser](https://github.com/eraser-dev/eraser/tree/main/charts/eraser)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
