---
title: Thanos
description: >-
    Highly available Prometheus setup with long term metric storage in S3.
icon: simple/prometheus
---

<h1 align="center">Thanos</h1>

<figure markdown="span">
  ![Thanos](../images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Highly available Prometheus setup with long term metric storage in S3.</figcaption>
</figure>

</br>

## Notes

Provides long-term storage offloading for Prometheus metrics using local Garage S3 (`garage-cluster-a`).

- **Thanos Sidecar**: Ships 2-hour TSDB blocks from Prometheus to the `prometheus-data` S3 bucket.
- **Thanos Store Gateway**: Queries historical TSDB blocks directly from S3.
- **Thanos Querier**: Exposes a unified PromQL endpoint queried by Grafana, fanning out queries to Prometheus (for recent data) and Store Gateway (for historical data).
- **Thanos Compactor**: Compacts historical blocks, generates 5m and 1h downsampled resolutions, and enforces bucket retention policies (90d raw, 1y 5m, indefinite 1h).

## Deployed Resources

| Component              | Details                                                               |
| ---------------------- | --------------------------------------------------------------------- |
| **Compute (Requests)** | `200m` CPU / `896Mi` Memory                                           |
| **Storage Requested**  | 100Gi Total &mdash; `100Gi` (ceph-block: compact)                      |
| **Connectivity**       | ClusterIP Services (`thanos-query`, `thanos-store`, `thanos-compact`) |
| **Storage Backend**    | Garage S3 (`prometheus-data` bucket on `garage-cluster-a`)            |
| **Observability**      | ServiceMonitor                                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `v0.42.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/thanos)
- **App Sources:**
    - [github.com/thanos-io/thanos](https://github.com/thanos-io/thanos)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
