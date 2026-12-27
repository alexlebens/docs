---
title: Version Checker
description: >-
    Kubernetes controller by Jetstack that monitors running container images on cl02tl against upstream registries and exports Prometheus drift and Kubernetes version metrics.
icon: material/tag-check-outline
---

<h1 align="center">Version Checker</h1>

<figure markdown="span">
  ![Version Checker](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Monitors live <code>cl02tl</code> container images against upstream registries and exports SemVer, digest, and Kubernetes channel drift metrics to Thanos.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/d/version-checker/version-checker?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

`version-checker` continuously inspects running pods across all namespaces on `cl02tl` to compare deployed container image tags and digests against upstream container registries. Metrics are scraped by `cl02tl` [Alloy](./alloy.md) and remote-written to `cl01tl`'s Thanos Receive endpoint with `cluster="cl02tl"`.

### Key Features

- **All-Container Cluster Discovery:** Runs with `--test-all-containers=true` and read-only cluster-wide pod visibility (`get`, `list`, `watch`) to track application, sidecar, and init containers across every namespace.
- **Registry Polling & Caching:** Caches upstream registry metadata (`--image-cache-timeout=24h`), requeues checks every `24h`, resyncs pod state every `24h`, monitors Kubernetes `stable` channel releases every `24h`, and configures `--graceful-shutdown-timeout=30s`.
- **Authenticated Registry Lookups:** Consumes Docker Hub credentials from [OpenBao](../cl01tl/openbao.md) (`/cl02tl/version-checker/dockerhub`) into `VERSION_CHECKER_DOCKER_USERNAME` / `VERSION_CHECKER_DOCKER_PASSWORD`, and a GitHub classic PAT (`read:packages`) from `/cl02tl/version-checker/ghcr` into `VERSION_CHECKER_GHCR_TOKEN` via `ExternalSecret`s under `cl02tl`'s existing `secret/data/cl02tl/*` policy.
- **Label-Preserving Scraping:** Exposed via `ServiceMonitor` on port `8080` every `1m` with `honorLabels: true` so container `namespace`, `pod`, and `container` labels remain intact when scraped by [Alloy](./alloy.md) and remote-written to Thanos with `cluster="cl02tl"`.
- **Right-Sized for Raspberry Pi 4:** Runs non-root (`UID/GID 65534`) with a read-only root filesystem, `RuntimeDefault` seccomp profile, all Linux capabilities dropped, and `GOMEMLIMIT=450MiB` within a `512Mi` memory limit (`25m` CPU / `128Mi` memory requested).

> [!NOTE]
> `cl02tl` raw `version_checker_*` metrics are stored in Thanos with `cluster="cl02tl"`. `cl01tl`'s [`version-checker` `PrometheusRule`s](../cl01tl/version-checker.md#alerting-escalation-policy) (recording rules and alerts) currently evaluate only `cl01tl`'s local Prometheus TSDB, and the shared Grafana dashboard does not yet expose a `$cluster` variable filter.

## Deployed Resources

| Component              | Details                    |
| ---------------------- | -------------------------- |
| **Compute (Requests)** | `25m` CPU / `128Mi` Memory |
| **Observability**      | ServiceMonitor             |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.12.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/version-checker)
- **App Sources:**
    - [github.com/jetstack/version-checker](https://github.com/jetstack/version-checker)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
