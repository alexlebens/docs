---
title: Yamtrack
description: >-
    A self hosted media tracker.
icon: material/folder-multiple-image
---

<h1 align="center">Yamtrack</h1>

<figure markdown="span">
  ![Yamtrack](/images/logos/yamtrack.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self hosted media tracker.</figcaption>
</figure>

<div align="center">
  <a href="https://yamtrack.alexlebens.dev" class="md-button md-button--app">Yamtrack</a>
</div>

</br>

## Notes

Yamtrack is a self-hosted media tracker for keeping track of watch history, ratings, and wishlists across movies, TV shows, and books.

It synchronizes seamlessly with [Jellyfin](./jellyfin.md) to record viewing sessions and maintain personal watchlists.

### Key Features

- **Media Tracking & Lists:** Manages progress, ratings, and custom watchlists across films, shows, and reading lists.
- **Jellyfin Sync:** Ingests live playback sessions and history directly from Jellyfin via webhooks and API polling.
- **Authentication:** Native OpenID Connect (OIDC) integration against Pocket ID via Django Allauth.
- **Database & Cache:** Backed by CloudNativePG PostgreSQL 18 with automated daily S3 backups, paired with a high-performance Valkey cache cluster.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `66m` CPU / `695Mi` Memory                                 |
| **Storage Requested**  | 13Gi Total &mdash; `1Gi` (ceph-block), `12Gi` (local-path) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`yamtrack.alexlebens.dev`)  |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 40 7 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.26.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/yamtrack)
- **App Sources:**
    - [github.com/FuzzyGrim/Yamtrack](https://github.com/FuzzyGrim/Yamtrack)
    - [github.com/FuzzyGrim/Yamtrack/pkgs/container/yamtrack](https://github.com/FuzzyGrim/Yamtrack/pkgs/container/yamtrack)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
