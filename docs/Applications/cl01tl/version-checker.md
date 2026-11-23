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
- **Registry Polling & Caching:** Caches upstream registry metadata (`--image-cache-timeout=24h`), requeues checks every `24h`, resyncs pod state every `24h`, monitors Kubernetes `stable` channel releases every `24h`, and configures `--graceful-shutdown-timeout=30s`.
- **Authenticated Registry Lookups:** Consumes Docker Hub credentials from [OpenBao](./openbao.md) (`/dockerhub/tokens/diun`) into `VERSION_CHECKER_DOCKER_USERNAME` / `VERSION_CHECKER_DOCKER_PASSWORD`, and a GitHub classic PAT (`read:packages`) from `/github/version-checker` into `VERSION_CHECKER_GHCR_TOKEN` so `ghcr.io` images use the native GitHub Packages client instead of the broken fallback path.
- **Label-Preserving Scraping:** Scraped by Prometheus on port `8080` every `1m` via `ServiceMonitor` with `honorLabels: true` so container `namespace`, `pod`, and `container` labels remain intact.
- **Hardened & Tuned Execution:** Runs non-root (`UID/GID 65534`) with a read-only root filesystem, `RuntimeDefault` seccomp profile, all Linux capabilities dropped, and `GOMEMLIMIT=900MiB` within a `1Gi` memory limit to handle large tag-list fetches without Go GC probe timeouts.
- **Workload Opt-Outs:** High-churn or custom-registry workloads unsupported by upstream v0.12.0 (`loki-canary`, `cilium-envoy`, `blog`, `docs`, `elastic-operator`, `tubearchivist` Elasticsearch, `mautrix-discord`, and `mautrix-whatsapp`) carry `enable.version-checker.io/<container>: "false"` pod annotations.
- **SemVer Classification & Deduplicated Dashboard:** Uses Prometheus recording rules (`version_checker:outdated_image:info` and `version_checker:outdated_image:type`) to classify every out-of-date image into `major`, `minor`, `patch`, or `digest` drift while filtering upstream suffix-vs-bare-tag false positives on CNPG PostgreSQL/PostGIS/VectorChord images (`18.7-standard-trixie` vs `18.6`, etc.). The `Version Checker` Grafana dashboard leads with a deduplicated **Outdated Images — Unique Summary** table (1 row per unique image with affected namespace and container counts) above the per-workload detail table and controller Loki logs.

### Alerting & Escalation Policy

`PrometheusRule` groups (`version-checker.recording` and `version-checker.alerts`) aggregate outdated-image, unavailable-image, and lookup-failure alerts by `(image, current_version, update_type)` (or `image`) rather than per namespace, so shared images such as Valkey or CloudNativePG Postgres fire a single cluster-wide alert instead of one per namespace. Escalation thresholds evaluate the running image's upstream build age (`time() - version_checker_image_timestamp` via `version_checker:outdated_image:age_seconds`) with a `1h` anti-flap debounce (`for: 1h`), while images lacking an OCI creation timestamp fall back to `VersionCheckerImageOutdatedUnknownAge` (`for: 7d`, `info`). `VersionCheckerLookupErrors` excludes Talos `registry.k8s.io/kube-{apiserver,controller-manager,scheduler}` static pods (which hit an upstream GCR path bug and are already tracked via `--kube-channel=stable`). Alertmanager routes notifications to `ntfy` and uses `inhibit_rules` (`equal: [namespace, alertname]`) so higher severity tiers automatically suppress lower ones for the same alert name:

| Condition / Drift Type                 | `info`                | `warning`                  | `critical`          |
| -------------------------------------- | --------------------- | -------------------------- | ------------------- |
| **Major Update (`X.y.z`)**             | —                     | `7d–30d` build (`for: 1h`) | `>=30d` (`for: 1h`) |
| **Minor Update (`x.Y.z`)**             | `7d–14d` (`for: 1h`)  | `14d–30d` (`for: 1h`)      | `>=30d` (`for: 1h`) |
| **Patch Update (`x.y.Z`)**             | `3d–14d` (`for: 1h`)  | `14d–30d` (`for: 1h`)      | `>=30d` (`for: 1h`) |
| **Digest / Non-SemVer Drift**          | `3d–14d` (`for: 1h`)  | `14d–30d` (`for: 1h`)      | `>=30d` (`for: 1h`) |
| **Outdated (No Build Timestamp)**      | `for: 7d` (`unknown`) | —                          | —                   |
| **Unavailable Upstream Image**         | —                     | `for: 24h`                 | —                   |
| **Kubernetes Behind `stable`**         | `for: 7d`             | `for: 30d`                 | —                   |
| **Lookup Failures (`> 50` / `6h`)**    | —                     | `for: 6h`                  | —                   |
| **Untracked Running Container**        | —                     | `for: 6h`                  | —                   |
| **Suffixed Tag Missing `match-regex`** | `for: 6h`             | —                          | —                   |
| **Controller Target Down (`absent`)**  | —                     | —                          | `for: 10m`          |

## Deployed Resources

| Component              | Details                                                                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `50m` CPU / `256Mi` Memory (`1Gi` Memory Limit)                                                                                      |
| **RBAC**               | `ClusterRole`, `ClusterRoleBinding`, `ServiceAccount` (`pods`: `get/list/watch`)                                                     |
| **Secrets**            | `ExternalSecret`s (`version-checker-dockerhub` from `/dockerhub/tokens/diun`, `version-checker-ghcr` from `/github/version-checker`) |
| **Observability**      | `ServiceMonitor` (`honorLabels: true`), `PrometheusRule`, Grafana Dashboard                                                          |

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
