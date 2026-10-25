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

Pretty dashboard to let me know that literally no one looks at my sites.

Ironically people actually do for some reason.

## Deployed Resources

| Component              | Details                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `61m` CPU / `620Mi` Memory                                                                 |
| **Storage Requested**  | 10Gi Total &mdash; `10Gi` (ceph-block)                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`rybbit.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 10 7 * * *` |
| VolSync Backups  | `0 10 * * 4`   |
| VolSync Backups  | `0 11 * * 4`   |
| VolSync Backups  | `20 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.9.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/rybbit)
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
