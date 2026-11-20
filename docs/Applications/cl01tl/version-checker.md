---
title: Version Checker
description: >-
    Kubernetes controller by Jetstack that monitors running container images against upstream registries and exports Prometheus drift and Kubernetes version metrics.
icon: material/tag-check-outline
---

<h1 align="center">Version Checker</h1>

<figure markdown="span">
  ![Version Checker](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Monitors live cluster container images against upstream registries and exports SemVer, digest, and Kubernetes channel drift metrics to Prometheus.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/d/version-checker/version-checker?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

`version-checker` continuously inspects running pods across all namespaces on `cl01tl` to compare deployed container image tags and digests against upstream container registries. Alongside Renovate (Git PR automation) and [Diun](./diun.md) (registry poll notifications), it acts as live runtime verification that pods on the cluster have actually rolled onto current releases.

### Key Features

- **All-Container Cluster Discovery:** Runs with `--test-all-containers=true` and read-only cluster-wide pod visibility (`get`, `list`, `watch`) to track application, sidecar, and init containers across every namespace.
- **Registry Polling & Caching:** Caches upstream registry metadata (`--image-cache-timeout=1h`), requeues checks every `2h`, resyncs pod state every `6h`, and monitors Kubernetes `stable` channel releases every `6h`.
- **Authenticated Docker Hub Lookups:** Consumes Docker Hub credentials synced from [OpenBao](./openbao.md) (`/dockerhub/tokens/diun`) via `ExternalSecret` into `VERSION_CHECKER_DOCKER_USERNAME` and `VERSION_CHECKER_DOCKER_PASSWORD` to avoid anonymous pull-rate limits.
- **Label-Preserving Scraping:** Scraped by Prometheus on port `8080` every `1m` via `ServiceMonitor` with `honorLabels: true` so container `namespace`, `pod`, and `container` labels remain intact.
- **Hardened Execution:** Runs non-root (`UID/GID 65534`) with a read-only root filesystem, `RuntimeDefault` seccomp profile, and all Linux capabilities dropped.
- **SemVer Classification & Dashboard:** Uses Prometheus recording rules (`version_checker:outdated_image:type`) to classify every out-of-date image into `major`, `minor`, `patch`, or `digest` drift and feeds the `Version Checker` Grafana dashboard alongside controller Loki logs.

### Alerting & Escalation Policy

`PrometheusRule` groups (`version-checker.recording` and `version-checker.alerts`) aggregate outdated workloads by `(namespace, container, image, current_version, update_type)` so pod restarts or subsequent upstream bumps do not reset alert timers. Alertmanager routes notifications to `ntfy` and uses `inhibit_rules` (`equal: [namespace, alertname]`) so higher age tiers automatically suppress lower severities for the same alert name:

| Condition / Drift Type                | `info` (3d / 7d) | `warning` (7d / 14d / 30d) | `critical` (30d / Down) |
| ------------------------------------- | ---------------- | -------------------------- | ----------------------- |
| **Major Update (`X.y.z`)**            | —                | `7d` (`for: 7d`)           | `30d` (`for: 30d`)      |
| **Minor Update (`x.Y.z`)**            | `7d` (`for: 7d`) | `14d` (`for: 14d`)         | `30d` (`for: 30d`)      |
| **Patch Update (`x.y.Z`)**            | `3d` (`for: 3d`) | `14d` (`for: 14d`)         | `30d` (`for: 30d`)      |
| **Digest / Non-SemVer Drift**         | `3d` (`for: 3d`) | `14d` (`for: 14d`)         | `30d` (`for: 30d`)      |
| **Unavailable Upstream Image**        | —                | `24h` (`for: 24h`)         | —                       |
| **Kubernetes Behind `stable`**        | `7d` (`for: 7d`) | `30d` (`for: 30d`)         | —                       |
| **Lookup Failures (`> 10` / `6h`)**   | —                | `6h` (`for: 6h`)           | —                       |
| **Controller Target Down (`absent`)** | —                | —                          | `10m` (`for: 10m`)      |

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `64Mi` Memory (`256Mi` Memory Limit)                                     |
| **RBAC**               | `ClusterRole`, `ClusterRoleBinding`, `ServiceAccount` (`pods`: `get/list/watch`)     |
| **Secrets**            | `ExternalSecret` (`version-checker-dockerhub` from OpenBao `/dockerhub/tokens/diun`) |
| **Observability**      | `ServiceMonitor` (`honorLabels: true`), `PrometheusRule`, Grafana Dashboard          |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.12.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/version-checker)
- **App Sources:**
    - [github.com/jetstack/version-checker](https://github.com/jetstack/version-checker)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
