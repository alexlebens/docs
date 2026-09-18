---
title: Diun
description: >-
    Diun (Docker Image Update Notifier) - Receives notifications and exposes Prometheus metrics when container images are updated on a registry.
icon: material/docker
---

<h1 align="center">Diun</h1>

<figure markdown="span">
  ![Diun](../images/logos/diun.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Docker Image Update Notifier - Scans running Kubernetes cluster pods and registries to detect outdated images.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/d/diun/diun?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Diun analyzes pods running in the Kubernetes cluster using the `kubernetes` provider, extracts container images, and queries remote registries (Docker Hub, GHCR, Quay, Harbor) for newer image versions and tags.

### Architecture & Workload Monitoring

- **Runtime Image Discovery**: Inspects workloads across non-system namespaces using the Kubernetes provider, acting as an in-cluster runtime alert mechanism alongside Renovate GitOps PRs.
- **Namespace Filtering**: Excludes low-level system and observability namespaces (`kube-system`, `rook-ceph`, `kube-prometheus-stack`, `talos`, `cilium-secrets`, `loki`, `blackbox`, `democratic-csi`) to focus monitoring on user applications.
- **SemVer & Tag Tracking**: Configured with global repository watching (`DIUN_DEFAULTS_WATCHREPO=true`) and Semantic Version sorting (`DIUN_DEFAULTS_SORTTAGS=semver`, max 10 tags) to detect new semver release tags rather than just digest mutations on static tags.
- **Rate Limit Management**: Paced with single-worker execution (`DIUN_WATCH_WORKERS=1`) and authenticated via Docker Hub personal access tokens mounted from OpenBao (`dockerhub/tokens/diun`) to avoid registry throttling.

### Storage, Probes & Observability

- **State Persistence (`/data`)**: 1Gi `ceph-block` PVC retaining historical image hashes and run states to prevent duplicate notifications across restarts.
- **Subsystem Health Checking**: Utilizes Diun's built-in `diun healthcheck` CLI tool for liveness and readiness exec probes, verifying gRPC, scheduler, and metrics listeners without generating HTTP socket aborts.
- **Metrics & Dashboards**: Emits Prometheus metrics on port `9090` scraped by a `ServiceMonitor` every minute, powering the custom Diun Grafana dashboard.
- **ntfy Dispatch**: Real-time notifications for outdated images are published directly to the `diun` topic on [ntfy](./ntfy.md).

## Deployed Resources

| Component              | Details                              |
| ---------------------- | ------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `50Mi` Memory            |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block) |
| **Authentication**     | Docker Hub Token (OpenBao)           |
| **Observability**      | ServiceMonitor, Grafana Dashboard    |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `4.33.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/diun)
- **App Sources:**
    - [github.com/crazy-max/diun](https://github.com/crazy-max/diun)
    - [hub.docker.com/r/crazymax/diun](https://hub.docker.com/r/crazymax/diun)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
