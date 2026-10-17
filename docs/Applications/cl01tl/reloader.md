---
title: Reloader
description: >-
    Reloader is a Kubernetes controller that watches changes in ConfigMaps and Secrets and triggers rolling upgrades on associated workloads.
icon: simple/kubernetes
---

<h1 align="center">Reloader</h1>

<figure markdown="span">
  ![Reloader](/images/logos/reloader.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes controller to watch changes in ConfigMaps and Secrets and trigger rolling upgrades on Pods.</figcaption>
</figure>

</br>

## Notes

Reloader continuously monitors changes in `ConfigMap` and `Secret` resources across the cluster and initiates automated rolling upgrades on dependent workloads (Deployments, StatefulSets, and DaemonSets) so they pick up updated configurations and secrets without manual intervention.

### Key Features

- **Automated Workload Restarts:** Automatically triggers rolling restarts when referenced ConfigMaps or Secrets are modified.
- **Opt-In Annotation Control:** Workloads opt into automatic reload monitoring via annotations, preventing unexpected restarts of unmonitored services:
    - `reloader.stakater.com/auto: "true"`: Automatically reloads when any referenced ConfigMap or Secret changes.
    - `configmap.reloader.stakater.com/reload: "<configmap-name>"`: Reloads specifically when the named ConfigMap changes.
    - `secret.reloader.stakater.com/reload: "<secret-name>"`: Reloads specifically when the named Secret changes.
- **Security & Hardening:** Runs with a hardened security context including non-root execution (`runAsUser: 65534`), read-only root filesystem (`readOnlyRootFilesystem: true`) backed by an `emptyDir` on `/tmp`, and all Linux capabilities dropped (`drop: [ALL]`).
- **Observability:** Exposes controller metrics on `:9090/metrics` scraped by Prometheus via `ServiceMonitor`, health status on `:9090/live` monitored by a Blackbox probe, and automated alerting via `PrometheusRule` (`ReloaderAbsent`, `ReloaderReloadFailed`).

## Deployed Resources

| Component              | Details                                         |
| ---------------------- | ----------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `50Mi` Memory                        |
| **Observability**      | Blackbox Probe, PrometheusRule, ServiceMonitor  |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.4.22`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/reloader)
- **App Sources:**
    - [github.com/stakater/Reloader](https://github.com/stakater/Reloader)
    - [hub.docker.com/r/stakater/reloader](https://hub.docker.com/r/stakater/reloader)
    - [github.com/stakater/Reloader/tree/master/deployments/kubernetes/chart/reloader](https://github.com/stakater/Reloader/tree/master/deployments/kubernetes/chart/reloader)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
