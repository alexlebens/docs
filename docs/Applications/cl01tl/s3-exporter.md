---
title: S3 Exporter
description: >-
    S3 bucket exporter exposing metrics size and number of objects.
icon: material/server-network
---

<h1 align="center">S3 Exporter</h1>

<figure markdown="span">
  ![S3 Exporter](/images/logos/amazon-s3.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An S3 bucket exporter exposing metrics size and number of objects.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyfhbwqqwaof?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

S3 Exporter provides continuous telemetry and capacity tracking across all S3 storage backends and tiers in the homelab. It queries bucket APIs periodically to report total object counts and byte volume, enabling capacity planning and egress/storage cost monitoring.

The deployment runs four parallel exporter controllers:

- **`a-ps02sn`:** Monitors Garage S3 storage cluster A hosted on the Synology NAS (`ps02sn`).
- **`b-cl01tl`:** Monitors Garage S3 storage cluster B hosted on Kubernetes worker nodes (`cl01tl`).
- **`c-ps10rp`:** Monitors off-site Garage S3 storage cluster C running on Raspberry Pi hardware (`ps10rp`).
- **`d-cs01bb`:** Monitors off-site cloud cold-storage buckets hosted on Backblaze B2 (`cs01bb`).

### Key Features

- **Multi-Target S3 Capacity Telemetry:** Tracks storage consumption, bucket quotas, and object growth rates across both local NVMe/HDD storage clusters and cloud tiers.
- **Dedicated Exporter Controllers:** Runs independent exporter daemons per storage tier to prevent API rate-limiting or latency contention.
- **Observability:** Prometheus metrics collected via `ServiceMonitor` definitions with custom scrape intervals (30 minutes for `b-cl01tl` and `c-ps10rp`, 6 hours for `a-ps02sn` and Backblaze B2) and visualized in Grafana.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `20m` CPU / `90Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `1.0.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/s3-exporter)
- **App Sources:**
    - [github.com/molu8bits/s3bucket_exporter](https://github.com/molu8bits/s3bucket_exporter)
    - [hub.docker.com/r/molu8bits/s3bucket_exporter](https://hub.docker.com/r/molu8bits/s3bucket_exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
