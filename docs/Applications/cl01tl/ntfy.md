---
title: ntfy
description: >-
    ntfy (pronounced "notify") is a simple HTTP-based pub-sub notification service.
icon: simple/ntfy
---

<h1 align="center">ntfy</h1>

<figure markdown="span">
  ![ntfy](/images/logos/ntfy.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A simple HTTP-based pub-sub notification service.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/4abe772d4ad285c34395ac63?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://ntfy.alexlebens.dev" class="md-button md-button--app">Ntfy</a>
</div>

</br>

## Notes

ntfy (pronounced "notify") serves as the centralized HTTP-based publish-subscribe notification service for the homelab, delivering instant push notifications and alerts across mobile devices, desktop clients, and webhooks.

Widely integrated across homelab infrastructure either natively (e.g., Harbor webhook templates, Kaneo, S3 backup alerts) or bridged via Apprise for service status reports, backup alerts, and automated job events.

### Key Features

- **Pub/Sub Notification Engine:** Lightweight Go daemon serving pub/sub endpoints with topic authentication, access control (`NTFY_AUTH_DEFAULT_ACCESS: "deny-all"`), rate limiting, and cached delivery.
- **Dedicated PostgreSQL Database:** Backed by CloudNativePG (`ntfy-postgresql-18-cluster`) for persistent user state, topic permissions, and notification history.
- **S3 Object Storage Attachments:** Caches attachments and media uploads directly in Tier B Garage S3 (`ntfy-assets` on [`garage-b`](garage-b.md)) with automated cross-tier replication to Tier A (Synology NAS) and Tier C (Raspberry Pi).
- **Public & Remote Connectivity:** Ingress routed through Traefik gateway (`ntfy.alexlebens.dev`) with a dedicated Cloudflare Tunnel (`cloudflared`, 2 replicas with `minAvailable: 1` `PodDisruptionBudget`) for mobile notification delivery.
- **High Availability:** Runs as a stateless `Recreate` singleton backed by a 3-instance CloudNativePG cluster (`switchoverDelay: 30`) and Garage S3 (`RF=3`), with `homelab.alexlebens.dev/ha-pre-evict: "true"`, `tolerationSeconds: 30`, and 2s readiness/startup probes for ~3–5s planned pre-migration.
- **Automated Webhook Templating:** Uses custom webhook notification templates mounted from a dedicated ConfigMap (`/etc/ntfy/templates`) for rich message formatting.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `25m` CPU / `220Mi` Memory                                                               |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (local-path)                                                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ntfy.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                               |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                        |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Postgres Backups          | `0 30 6 * * *` |
| S3 Backups (Raspberry Pi) | `35 2 * * 1`   |
| S3 Backups (Synology NAS) | `35 3 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.38.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/ntfy)
- **App Sources:**
    - [github.com/binwiederhier/ntfy](https://github.com/binwiederhier/ntfy)
    - [hub.docker.com/r/binwiederhier/ntfy](https://hub.docker.com/r/binwiederhier/ntfy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
