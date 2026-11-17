---
title: Loki
description: >-
    Loki is a horizontally-scalable, highly-available, multi-tenant log aggregation system inspired by Prometheus.
icon: material/text-box
---

<h1 align="center">Loki</h1>

<figure markdown="span">
  ![Loki](/images/logos/loki.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A horizontally-scalable, highly-available, multi-tenant log aggregation system inspired by Prometheus.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyeak26mnswa?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://loki.alexlebens.dev" class="md-button md-button--app">Loki</a>
</div>

</br>

## Notes

Loki is a horizontally scalable, multi-tenant log aggregation system inspired by Prometheus. It is designed to be cost-effective and easy to operate, indexing only metadata labels rather than full-text indexing the log payload, while delegating raw log chunk storage to high-durability object storage.

Within the homelab observability stack, Loki collects and indexes logs streamed across cluster nodes via Grafana Alloy DaemonSets. Log streams are preserved with configurable retention policies and backed by Garage S3 object storage (`loki-data` bucket). Logs are directly queryable and visualized within Grafana alongside Prometheus metrics.

### Key Features

- **Log Stream Aggregation:** Ingests container and pod stdout/stderr logs from all cluster nodes using node-local Grafana Alloy collectors.
- **S3 Object Storage:** Stores compacted log chunks and TSDB index files in Garage S3 (`loki-data` bucket) for scalable, durable retention.
- **Grafana Integration:** Native datasource integration with Grafana (`loki` datasource UID) and pre-configured operational dashboards in the `platform` folder.
- **In-Memory Caching:** High-throughput query and chunk caching powered by dedicated Memcached instances (`chunks-cache` and `results-cache`).
- **Observability:** Monitored via synthetic Blackbox uptime probes, Prometheus `ServiceMonitor` scraping, and automated canary probes.

## Deployed Resources

| Component              | Details                                               |
| ---------------------- | ----------------------------------------------------- |
| **Compute (Requests)** | `305m` CPU / `4.2Gi` Memory                           |
| **Storage Requested**  | 10Gi Total &mdash; `10Gi` (ceph-block)                |
| **Connectivity**       | HTTPRoute via traefik-gateway (`loki.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard     |

## Schedules & Backups

| Job Type          | Schedule    |
| ----------------- | ----------- |
| S3 Bucket Backups | `0 3 * * 0` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.7.10`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/loki)
- **App Sources:**
    - [github.com/grafana/loki](https://github.com/grafana/loki)
    - [github.com/grafana/alloy](https://github.com/grafana/alloy)
    - [github.com/grafana-community/helm-charts/tree/main/charts/loki](https://github.com/grafana-community/helm-charts/tree/main/charts/loki)
    - [github.com/grafana/alloy/tree/main/operations/helm/charts/alloy](https://github.com/grafana/alloy/tree/main/operations/helm/charts/alloy)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
