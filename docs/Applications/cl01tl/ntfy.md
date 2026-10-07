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
  <a href="https://grafana.alexlebens.dev/goto/efoyf0e3zhnggc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://ntfy.alexlebens.dev" class="md-button md-button--app">Ntfy</a>
</div>

</br>

## Notes

A Pub/Sub based notification service.

Very useful service that sends notifications to my phone and is widely adopted by a lot of other apps or has bridging support such as through [apprise](https://github.com/caronc/apprise).

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `11m` CPU / `60Mi` Memory                                                                |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ntfy.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                               |
| **Storage**            | S3 Bucket (`ntfy-assets` on Synology NAS)                                                |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                        |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Ntfy Tasks                | `0 15 6 * * *` |
| S3 Backups (Synology NAS) | `0 0 * * *`    |
| S3 Backups (Raspberry Pi) | `0 0 * * *`    |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.28.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/ntfy)
- **App Sources:**
    - [github.com/binwiederhier/ntfy](https://github.com/binwiederhier/ntfy)
    - [hub.docker.com/r/binwiederhier/ntfy](https://hub.docker.com/r/binwiederhier/ntfy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
