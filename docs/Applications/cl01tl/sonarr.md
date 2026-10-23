---
title: Sonarr
description: >-
    Sonarr is a PVR for Usenet and BitTorrent users.
icon: simple/sonarr
---

<h1 align="center">Sonarr</h1>

<figure markdown="span">
  ![Sonarr](/images/logos/sonarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A PVR for Usenet and BitTorrent users.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyfl0kkjn5sc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://sonarr.alexlebens.dev" class="md-button md-button--app">Sonarr</a>
</div>

</br>

## Notes

Should rarely be access, manage through [Seerr](./seerr/)

Connects to [qbittorrent](./qbittorrent) with support from [prowlarr](./prowlarr) and [unpackerr](./unpackerr).

3 separate instances for different media types.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `250Mi` Memory                                |
| **Storage Requested**  | 21Gi Total &mdash; `20Gi` (ceph-block), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sonarr.alexlebens.dev`)    |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                 |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard          |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 15 7 * * *` |
| VolSync Backups  | `40 11 * * *`  |
| VolSync Backups  | `5 10 * * 1`   |
| VolSync Backups  | `5 11 * * 1`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.20.3014-ls329`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sonarr)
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
