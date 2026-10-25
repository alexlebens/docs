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

Hooks into [Jellyfin](./jellyfin) for keeping track of watch history.

Also where I keep my watch list for movies, tv, and even books I want to watch/read in the future.

I really like the UI for some reason.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `36m` CPU / `473Mi` Memory                                |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`yamtrack.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                  |
| **Authentication**     | Pocket ID (OIDC SSO)                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 45 7 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.26.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/yamtrack)
- **App Sources:**
    - [github.com/FuzzyGrim/Yamtrack](https://github.com/FuzzyGrim/Yamtrack)
    - [github.com/FuzzyGrim/Yamtrack/pkgs/container/yamtrack](https://github.com/FuzzyGrim/Yamtrack/pkgs/container/yamtrack)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
