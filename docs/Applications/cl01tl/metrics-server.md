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

Metrics Server is a cluster-wide aggregator of resource usage data in the `cl01tl` Talos Kubernetes cluster. It collects container and node metrics (CPU and memory utilization) from kubelets via the Summary API and exposes them through the Kubernetes Metrics API (`metrics.k8s.io`).

These metrics provide the primary telemetry source for core cluster autoscaling mechanisms such as the Horizontal Pod Autoscaler (HPA) and Vertical Pod Autoscaler (VPA), as well as diagnostic commands like `kubectl top nodes` and `kubectl top pods`. Real-time workload usage statistics visualized in [Headlamp](./headlamp.md) are also backed by this service.

### Key Features

- **Core Autoscaling Telemetry:** Serves the `metrics.k8s.io` aggregation API pipeline powering HPA, VPA, and `kubectl top`.
- **High-Availability & Scheduling Resilience:** Deployed with 2 replicas and strict Pod Anti-Affinity across worker node hostnames (`kubernetes.io/hostname`), protected by a `PodDisruptionBudget` (`minAvailable: 1`) to guarantee continuous API availability during node maintenance.
- **Node-Status Port & Kubelet Resolution:** Configured to resolve kubelets via internal IP, external IP, or hostname (`--kubelet-preferred-address-types=InternalIP,ExternalIP,Hostname`) with a 15-second metric scrape resolution (`--metric-resolution=15s`).
- **Hardened Security Context:** Pods enforce a `RuntimeDefault` seccomp profile with temporary certificate storage isolated to `/tmp`.
- **Observability:** Exposes internal metrics scraped by Prometheus via a `ServiceMonitor` in the cluster monitoring stack.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `70Mi` Memory |
| **Observability**      | ServiceMonitor            |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v0.9.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/metrics-server)
- **App Sources:**
    - [github.com/kubernetes-sigs/metrics-server](https://github.com/kubernetes-sigs/metrics-server)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fmetrics-server%2Fmetrics-server](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fmetrics-server%2Fmetrics-server)
    - [github.com/kubernetes-sigs/metrics-server/tree/master/charts/metrics-server](https://github.com/kubernetes-sigs/metrics-server/tree/master/charts/metrics-server)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
