---
title: Metrics Server
description: >-
    Metrics Server is a scalable, efficient source of container resource metrics for Kubernetes built-in autoscaling pipelines.
icon: simple/kubernetes
---

<h1 align="center">Metrics Server</h1>

<figure markdown="span">
  ![Metrics Server](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A scalable, efficient source of container resource metrics for Kubernetes built-in autoscaling pipelines.</figcaption>
</figure>

</br>

## Notes

Core Kubernetes service that provides basic metrics on CPU, memory, and disk that is used by Kubernetes for tooling such as scaling. Also, what is seen in [Headlamp](./headlamp) for live stats.

Like some other services, it happily runs in the background without trouble.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `60Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.9.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/metrics-server)
- **App Sources:**
    - [github.com/kubernetes-sigs/metrics-server](https://github.com/kubernetes-sigs/metrics-server)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fmetrics-server%2Fmetrics-server](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fmetrics-server%2Fmetrics-server)
    - [github.com/kubernetes-sigs/metrics-server/tree/master/charts/metrics-server](https://github.com/kubernetes-sigs/metrics-server/tree/master/charts/metrics-server)
