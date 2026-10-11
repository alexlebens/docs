---
title: Donetick
description: >-
    Open-source task and chore management application for individuals, families, and teams.
icon: material/checkbox-marked-circle-outline
---

<h1 align="center">Donetick</h1>

<figure markdown="span">
  ![Donetick](/images/logos/donetick.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open-source task and chore management application for organizing daily tasks, recurring chores, and shared household responsibilities.</figcaption>
</figure>

<div align="center">
  <a href="https://donetick.alexlebens.dev" class="md-button md-button--app">Donetick</a>
</div>

</br>

## Notes

Donetick is an open-source task and chore manager designed for collaborative tracking, scheduling, and habit management across individuals, families, and teams.

### Key Architecture & Features

- **Collaborative Circles:** Organize tasks into dedicated circles with role-based member assignments (admin, manager, member) and shared chore tracking.
- **Natural Language Parsing:** Automatically parses dates, recurrences, and priorities from phrases (e.g., _"Take out the recycling every Tuesday at 7pm"_).
- **Gamification & Habit Tracking:** Earn points and track progress streaks to incentivize regular completion of household responsibilities.
- **Multi-Tier S3 Object Storage:** Task attachments and photos stored on dedicated in-cluster Tier B Garage S3 (`donetick-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Dedicated Database:** CloudNative-PG Postgres 18 cluster with scheduled daily backups to S3 object storage.
- **Email Notifications:** Integrated automated chore reminders and digest emails via in-cluster Postfix SMTP relay.
- **Authentication & SSO:** Single Sign-On via Pocket-ID OIDC with automatic client registration and admin role mapping (`DT_OAUTH2_ADMIN_GROUPS: admin`).
- **Security & Hardening:** Enforces `seccompProfile: { type: RuntimeDefault }`, non-root execution (`runAsNonRoot: true`, UID/GID `1000`), dropped Linux capabilities (`drop: [ALL]`), and a read-only root filesystem (`readOnlyRootFilesystem: true`).
- **Observability:** Synthetic HTTP probes monitored by Prometheus Blackbox exporter (`common-helpers`) both internally (`http://donetick.donetick:80`) and externally (`https://donetick.alexlebens.dev`), with Homepage integration on `HTTPRoute`.

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `5m` CPU / `30Mi` Memory                                                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`donetick.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)                 |
| **Database / Cache**   | CloudNativePG (PostgreSQL 18)                                                                                |
| **Object Storage**     | Dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md) `b.s3.alexlebens.dev`) with multi-tier replication |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                         |
| **Observability**      | Blackbox Probe (`common-helpers`), ServiceMonitor                                                            |

## Schedules & Backups

| Job Type          | Schedule       |
| ----------------- | -------------- |
| Donetick Tasks    | `0 10 5 * * *` |
| S3 Bucket Backups | `5 3 * * *`    |
| S3 Bucket Backups | `30 2 * * 2`   |
| S3 Bucket Backups | `0 2 * * 2`    |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.1.80`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/donetick)
- **App Sources:**
    - [github.com/donetick/donetick](https://github.com/donetick/donetick)
    - [hub.docker.com/r/donetick/donetick](https://hub.docker.com/r/donetick/donetick)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
