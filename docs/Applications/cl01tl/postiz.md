---
title: Postiz
description: >-
    Postiz offers everything you need to manage your social media posts, build an audience, capture leads, and grow your business.
icon: simple/postiz
---

<h1 align="center">Postiz</h1>

<figure markdown="span">
  ![Postiz](/images/logos/postiz.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Offers everything you need to manage your social media posts, build an audience, capture leads, and grow your business.</figcaption>
</figure>

<div align="center">
  <a href="https://postiz.alexlebens.dev/auth" class="md-button md-button--app">Postiz</a>
  <a href="https://postiz.alexlebens.dev" class="md-button md-button--app">Postiz</a>
</div>

</br>

## Notes

Postiz is an open-source social media management and scheduling application deployed on the `cl01tl` cluster. Designed to create, schedule, and automate posts across multiple social networks and blogs, Postiz delegates complex multi-step workflows, retry logic, and deferred scheduling to a distributed Temporal orchestrator backend.

### Key Features

- **Omnichannel Social Scheduling:** Manages content scheduling, rich media posts, audience engagement, and publishing pipelines across multiple platforms.
- **Temporal Workflow Orchestration:** Offloads scheduling routines, external API interactions, rate limiting, and publishing tasks to a dedicated Temporal server cluster backed by PostgreSQL persistence.
- **Temporal Web UI:** Features an integrated Temporal Web dashboard accessible via `postiz-temporal.alexlebens.dev` for visual workflow monitoring and execution tracing.
- **High-Performance Caching & Queuing:** Uses Valkey as an in-memory key-value store and caching layer for responsive web dashboard operations.
- **Ceph Block Persistence:** Stores application state and uploaded media across dedicated Ceph block storage volumes (`postiz-config` and `postiz-uploads`) protected by daily and weekly VolSync replication schedules.
- **Authentication:** Protected by Pocket ID (`AlexAuth`) Single Sign-On across both Postiz and the Temporal UI via OIDC authentication.
- **Secure Public & Internal Access:** Routes public traffic through Cloudflare Zero Trust tunnels and cluster ingress via Traefik Gateway HTTPRoutes, with transactional notifications handled by Postfix SMTP.

## Deployed Resources

| Component              | Details                                                                                                                    |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `211m` CPU / `2.3Gi` Memory                                                                                                |
| **Storage Requested**  | 25Gi Total &mdash; `13Gi` (ceph-block), `12Gi` (local-path)                                                                |
| **Connectivity**       | HTTPRoute via traefik-gateway (`postiz-temporal.alexlebens.dev, postiz.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 35 6 * * *` |
| VolSync Backups  | `35 10 * * *`  |
| VolSync Backups  | `40 10 * * *`  |
| VolSync Backups  | `55 10 * * 2`  |
| VolSync Backups  | `55 10 * * 3`  |
| VolSync Backups  | `55 9 * * 2`   |
| VolSync Backups  | `55 9 * * 3`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.25.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/postiz)
- **App Sources:**
    - [github.com/gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)
    - [github.com/gitroomhq/postiz-app/pkgs/container/postiz-app](https://github.com/gitroomhq/postiz-app/pkgs/container/postiz-app)
    - [hub.docker.com/r/temporalio/server](https://hub.docker.com/r/temporalio/server)
    - [hub.docker.com/r/temporalio/admin-tools](https://hub.docker.com/r/temporalio/admin-tools)
    - [hub.docker.com/r/temporalio/ui](https://hub.docker.com/r/temporalio/ui)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/temporalio/helm-charts/tree/main/charts/temporal](https://github.com/temporalio/helm-charts/tree/main/charts/temporal)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
