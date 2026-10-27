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
  <a href="https://postiz.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://postiz.alexlebens.dev" class="md-button md-button--app">Postiz</a>
</div>

</br>

## Notes

So dumb and complex to set up, has hard dependency on [Temporal](https://github.com/temporalio).

Haven't begun to use, but want to connect to automate posting of my blog.

## Deployed Resources

| Component              | Details                                                                                                                    |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `186m` CPU / `1.6Gi` Memory                                                                                                |
| **Storage Requested**  | 13Gi Total &mdash; `13Gi` (ceph-block)                                                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`postiz-temporal.alexlebens.dev, postiz.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 35 6 * * *` |
| VolSync Backups  | `30 10 * * *`  |
| VolSync Backups  | `35 10 * * *`  |
| VolSync Backups  | `55 10 * * 1`  |
| VolSync Backups  | `55 10 * * 2`  |
| VolSync Backups  | `55 9 * * 1`   |
| VolSync Backups  | `55 9 * * 2`   |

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
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
