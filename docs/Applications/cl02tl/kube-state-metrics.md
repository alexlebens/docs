---
title: Kube State Metrics
description: >-
    Kube State Metrics exposes Kubernetes object state metrics on cl02tl for collection by Alloy.
icon: simple/kubernetes
---

<h1 align="center">Kube State Metrics</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Generates Prometheus metrics from Kubernetes API object state on <code>cl02tl</code> for scraping by Alloy.</figcaption>
</figure>

</br>

## Notes

`kube-state-metrics` runs as a single hardened replica in the `kube-state-metrics` namespace and is scraped every `30s` by [Alloy](alloy.md), which forwards metrics with `cluster="cl02tl"` to `cl01tl` Prometheus via `remote_write`.

### Security & RBAC

- **No Secrets Collector:** Explicitly sets `collectors:` without `secrets`, avoiding cluster-wide Secret list/watch permissions (`KSV-0041`) with zero `.trivyignore` entries required.
- **Hardened Security Context:** Runs non-root (`65534`), `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp profile, and all Linux capabilities dropped.

## Deployed Resources

| Component              | Details                                             |
| ---------------------- | --------------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `40Mi` Memory (limit `128Mi`)            |
| **Workload**           | `Deployment` (`kube-state-metrics`, 1 replica)      |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.21.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/kube-state-metrics)
- **App Sources:**
    - [github.com/kubernetes/kube-state-metrics](https://github.com/kubernetes/kube-state-metrics)
    - [registry.k8s.io/kube-state-metrics/kube-state-metrics](https://registry.k8s.io/kube-state-metrics/kube-state-metrics)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/kube-state-metrics](https://github.com/prometheus-community/helm-charts/tree/main/charts/kube-state-metrics)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
