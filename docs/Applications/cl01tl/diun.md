---
title: Diun
description: >-
    Diun (Docker Image Update Notifier) - Receives notifications and exposes Prometheus metrics when container images are updated on a registry.
icon: material/docker
---

<h1 align="center">Diun</h1>

<figure markdown="span">
  ![Diun](/images/logos/diun.webp){ width="200" loading=lazy .no-image-shadow }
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
- **Namespace Filtering**: Excludes low-level system and observability namespaces (`kube-system`, `kube-public`, `kube-node-lease`, `rook-ceph`, `talos`, `cilium`, `cilium-secrets`, `kube-prometheus-stack`, `loki`) to focus monitoring on user applications.
- **Declarative Config & SemVer Tag Filtering**: Configured via `diun.yml` mounted from a `ConfigMap` (with Stakater Reloader auto-restart), enabling global repository watching (`watchRepo: true`), Semantic Version sorting (`sortTags: semver`, `maxTags: 3`), and `excludeTags` rules that filter out PR previews, commit SHAs, raw timestamp builds, floating major/minor alias tags, pre-releases, and non-`linux/amd64` / Windows tags.
- **Schedule & Rate Limit Management**: Runs daily at `09:00` (`0 9 * * *`) as a safety net behind Renovate with 4 concurrent watch workers (`workers: 4`), manifest digest pre-checks (`compareDigest: true`), and Docker Hub personal access token authentication from OpenBao (`dockerhub/tokens/diun`).

### Storage, Probes & Observability

- **State Persistence (`/data`)**: 1Gi `ceph-block` PVC retaining historical image hashes and run states to prevent duplicate notifications across restarts.
- **Subsystem Health Checking**: Utilizes Diun's built-in `diun healthcheck` CLI tool for liveness and readiness exec probes, verifying gRPC, scheduler, and metrics listeners without generating HTTP socket aborts.
- **Observability & Grafana Dashboard**: The integrated dashboard surfaces a KPI overview (outdated/actionable images, tracked images, check errors, last watch run, and run duration), latest-run and time-range outdated image tables with update types (`New Tag` / `Tag Updated`) filtering out `@sha256:` digest-pinned pod bumps, watch run status and duration trends, failed image checks, Loki discovery logs, and a collapsible instance and runtime health section scraped via the `ServiceMonitor`.
- **ntfy Dispatch**: Real-time notifications for outdated images are published directly to the `diun` topic on [ntfy](./ntfy.md).

### Security & RBAC Configuration

- **Read-Only Cluster Discovery**: Binds a dedicated `ClusterRole` restricted to read-only actions (`get`, `list`, `watch`) on cluster `pods` and `namespaces` with service account token auto-mounting enabled.
- **Hardened Deployment**: Configured to run as non-root (`runAsNonRoot: true`, UID/GID `1000`, `fsGroup: 1000`), drops all capabilities (`drop: [ALL]`), disallows privilege escalation, enforces a read-only root filesystem, and sets `seccompProfile: { type: RuntimeDefault }`.

## Deployed Resources

| Component              | Details                              |
| ---------------------- | ------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `110Mi` Memory           |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block) |
| **Observability**      | ServiceMonitor, Grafana Dashboard    |

## Schedules & Backups

| Job Type   | Schedule    |
| ---------- | ----------- |
| Diun Tasks | `0 9 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.34.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/diun)
- **App Sources:**
    - [github.com/crazy-max/diun](https://github.com/crazy-max/diun)
    - [hub.docker.com/r/crazymax/diun](https://hub.docker.com/r/crazymax/diun)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
