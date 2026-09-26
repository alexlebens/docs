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

Donetick is an open-source task and chore manager designed for collaborative tracking, scheduling, and habit management.

Key features include:

- **Collaborative Circles:** Organize tasks individually or across shared circles with family or group members.
- **Natural Language Parsing:** Automatically schedules tasks from phrases (e.g., "Take out the trash every Monday at 6pm").
- **Gamification:** Points system and progress analytics for chore completion.
- **Attachments:** Cloud object storage integration via Garage S3 for task photos and files.
- **Database:** Dedicated CloudNative-PG Postgres 18 cluster with scheduled backups to Garage.
- **Email Notifications:** Automated email relay via in-cluster Postfix SMTP.
- **Authentication:** Single Sign-On via Pocket-ID OIDC with automatic client registration.
- **Connectivity:** Publicly accessible via dedicated Cloudflare Tunnel and Traefik Gateway API.

## Deployed Resources

| Component              | Details                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `26m` CPU / `84Mi` Memory                                                                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`donetick.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                               |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 10 5 * * *` |
| Donetick Tasks   | `0 0 * * *`    |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.1.79`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/donetick)
- **App Sources:**
    - [github.com/donetick/donetick](https://github.com/donetick/donetick)
    - [hub.docker.com/r/donetick/donetick](https://hub.docker.com/r/donetick/donetick)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
