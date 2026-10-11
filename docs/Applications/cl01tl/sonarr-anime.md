---
title: Sonarr Anime
description: >-
    Sonarr Anime
icon: simple/sonarr
---

<h1 align="center">Sonarr Anime</h1>

<figure markdown="span">
  ![Sonarr Anime](/images/logos/sonarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Sonarr Anime</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyfml6krocgb?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://sonarr-anime.alexlebens.dev" class="md-button md-button--app">Sonarr Anime</a>
</div>

</br>

## Notes

Anime instance of [Sonarr](./sonarr).

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `200Mi` Memory                                    |
| **Storage Requested**  | 21Gi Total &mdash; `20Gi` (ceph-block), `1Gi` (nfs-client)    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sonarr-anime.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                    |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                            |
| **Observability**      | Blackbox Probe, ServiceMonitor                                |

## Schedules & Backups

| Job Type           | Schedule       |
| ------------------ | -------------- |
| Sonarr-anime Tasks | `0 25 7 * * *` |
| VolSync Backups    | `50 11 * * *`  |
| VolSync Backups    | `5 11 * * 3`   |
| VolSync Backups    | `5 10 * * 3`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.20.3014-ls327`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sonarr-anime)
- **App Sources:**
    - [github.com/Sonarr/Sonarr](https://github.com/Sonarr/Sonarr)
    - [github.com/linuxserver/docker-sonarr](https://github.com/linuxserver/docker-sonarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-sonarr/pkgs/container/sonarr](https://github.com/linuxserver/docker-sonarr/pkgs/container/sonarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
