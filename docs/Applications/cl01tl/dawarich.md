---
title: Dawarich
description: >-
    Dawarich is a self-hostable web app designed to replace Google Timeline (aka Google Location History).
icon: material/earth
---

<h1 align="center">Dawarich</h1>

<figure markdown="span">
  ![Dawarich](/images/logos/dawarich.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Dawarich](/images/logos/dawarich-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hostable web app designed to replace Google Timeline (aka Google Location History).</figcaption>
</figure>

<div align="center">
  <a href="https://dawarich.alexlebens.dev" class="md-button md-button--app">Dawarich</a>
</div>

</br>

## Notes

Requires the provided Android app for tracking. Imported historical data from Google timelines. Provides a history of places I've been.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `31m` CPU / `729Mi` Memory                                |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (ceph-block)                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`dawarich.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                  |
| **Authentication**     | Pocket ID (OIDC SSO)                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

| Job Type         | Schedule      |
| ---------------- | ------------- |
| Postgres Backups | `0 5 5 * * *` |
| VolSync Backups  | `10 8 * * *`  |
| VolSync Backups  | `35 10 * * 1` |
| VolSync Backups  | `35 9 * * 1`  |
| VolSync Backups  | `5 8 * * *`   |
| VolSync Backups  | `35 10 * * 0` |
| VolSync Backups  | `35 9 * * 0`  |
| VolSync Backups  | `15 8 * * *`  |
| VolSync Backups  | `35 10 * * 2` |
| VolSync Backups  | `35 9 * * 2`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.15.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/dawarich)
- **App Sources:**
    - [github.com/Freika/dawarich](https://github.com/Freika/dawarich)
    - [hub.docker.com/r/freikin/dawarich](https://hub.docker.com/r/freikin/dawarich)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
