---
title: Thanos
description: >-
    Highly available Prometheus setup with long term metric storage in S3.
icon: simple/prometheus
---

<h1 align="center">Thanos</h1>

<figure markdown="span">
  ![Thanos](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Highly available Prometheus setup with long term metric storage in S3.</figcaption>
</figure>

</br>

## Notes

Thanos provides highly available, long-term metric storage offloading for Prometheus metrics into local Garage S3 (`garage-cluster-a`).

### Key Features

- **Thanos Sidecar:** Ships 2-hour TSDB blocks from Prometheus to the `prometheus-data` S3 bucket.
- **Thanos Receive:** Ingests Prometheus remote-write metrics from external clusters (such as `cl02tl`), retains 2d locally on `50Gi` Ceph block storage, and uploads 2-hour TSDB blocks to the `prometheus-data` S3 bucket.
- **Thanos Store Gateway:** Queries historical TSDB blocks directly from S3 object storage.
- **Thanos Querier:** Exposes a unified PromQL endpoint, fanning out queries to Prometheus (for recent data) and Store Gateway (for historical data).
- **Thanos Query Frontend:** Caching and query-splitting proxy sitting in front of the Querier; accelerates Grafana dashboard range queries with 24h parallel splitting and snappy-compressed in-memory caching.
- **Thanos Compactor:** Compacts historical blocks, generates 5m and 1h downsampled resolutions, and enforces bucket retention policies (15d raw, 90d 5m, indefinite 1h).
- **Observability:** Exposes internal Query Frontend, Querier, Store Gateway, Compactor, and S3 bucket operation metrics scraped by Prometheus and visualized in the `Thanos` Grafana dashboard (`platform` folder).

## Deployed Resources

| Component              | Details                                  |
| ---------------------- | ---------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `130Mi` Memory               |
| **Storage Requested**  | 250Gi Total &mdash; `250Gi` (ceph-block) |
| **Observability**      | ServiceMonitor, Grafana Dashboard        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.42.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/thanos)
- **App Sources:**
    - [github.com/thanos-io/thanos](https://github.com/thanos-io/thanos)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
