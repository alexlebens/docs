---
title: Rybbit
description: >-
    Rybbit - open-source and privacy-friendly alternative to Google Analytics that is 10x more intuitive.
icon: material/radar
---

<h1 align="center">Rybbit</h1>

<figure markdown="span">
  ![Rybbit](/images/logos/rybbit.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open-source and privacy-friendly alternative to Google Analytics that is 10x more intuitive.</figcaption>
</figure>

<div align="center">
  <a href="https://rybbit.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://rybbit.alexlebens.dev" class="md-button md-button--app">Rybbit</a>
</div>

</br>

## Notes

Rybbit is a modern, privacy-focused web analytics platform engineered as a clean alternative to Google Analytics. It collects visitor analytics, session recordings, page navigation flows, and conversion metrics across personal websites and hosted homelab services without cookie banners or invasive tracking scripts.

The system is deployed with a decoupled microservice architecture:

- **`backend` Controller:** Node.js API processing analytics ingest and telemetry events.
- **`client` Controller:** Next.js reactive frontend providing intuitive dashboards.
- **`clickhouse` Controller:** ClickHouse columnar database optimized for real-time analytics aggregations.
- **CloudNativePG PostgreSQL:** Stores user accounts, organizations, sites, and metadata configurations.
- **Cloudflare Tunnel (`cloudflared`):** Securely ingests external tracking beacons from public domains.

### Key Features

- **Privacy-First Real-Time Telemetry:** Lightweight tracking without cookies, fully compliant with GDPR/CCPA.
- **Columnar Event Storage:** High-throughput event processing and lightning-fast analytical queries powered by ClickHouse.
- **CloudNativePG Integration:** Resilient PostgreSQL clustering with automated WAL archiving and daily S3 backups.
- **Tiered Backups:** ClickHouse persistent volume state backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Prometheus metrics collected from ClickHouse and Cloudflared via `ServiceMonitor`, verified by synthetic Blackbox probes.

## Deployed Resources

| Component              | Details                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `105m` CPU / `738Mi` Memory                                                                |
| **Storage Requested**  | 22Gi Total &mdash; `10Gi` (ceph-block), `12Gi` (local-path)                                |
| **Connectivity**       | HTTPRoute via traefik-gateway (`rybbit.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 25 7 * * *` |
| VolSync Backups  | `0 10 * * 4`   |
| VolSync Backups  | `0 11 * * 4`   |
| VolSync Backups  | `20 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.10.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/rybbit)
- **App Sources:**
    - [github.com/rybbit-io/rybbit](https://github.com/rybbit-io/rybbit)
    - [github.com/rybbit-io/rybbit/pkgs/container/rybbit-backend](https://github.com/rybbit-io/rybbit/pkgs/container/rybbit-backend)
    - [github.com/rybbit-io/rybbit/pkgs/container/rybbit-client](https://github.com/rybbit-io/rybbit/pkgs/container/rybbit-client)
    - [hub.docker.com/r/clickhouse/clickhouse-server/](https://hub.docker.com/r/clickhouse/clickhouse-server/)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
