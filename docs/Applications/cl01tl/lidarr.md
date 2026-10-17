---
title: Lidarr
description: >-
    Lidarr is a music collection manager for Usenet and BitTorrent users.
icon: material/music
---

<h1 align="center">Lidarr</h1>

<figure markdown="span">
  ![Lidarr](/images/logos/lidarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A music collection manager for Usenet and BitTorrent users.</figcaption>
</figure>

<div align="center">
  <a href="https://lidarr.alexlebens.dev" class="md-button md-button--app">Lidarr</a>
</div>

</br>

## Notes

Connects to [qbittorrent](./qbittorrent), [slskd](./slskd) with support from [Prowlarr](./prowlarr) and [Unpackerr](./unpackerr).

Runs on nightly branch to integrate plugins.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `300Mi` Memory                                |
| **Storage Requested**  | 11Gi Total &mdash; `10Gi` (ceph-block), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`lidarr.alexlebens.dev`)    |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                 |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type        | Schedule       |
| --------------- | -------------- |
| Lidarr Tasks    | `0 45 5 * * *` |
| VolSync Backups | `20 9 * * *`   |
| VolSync Backups | `45 10 * * 1`  |
| VolSync Backups | `45 9 * * 1`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.1.6-nightly`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/lidarr)
- **App Sources:**
    - [github.com/Lidarr/Lidarr](https://github.com/Lidarr/Lidarr)
    - [github.com/linuxserver/docker-lidarr](https://github.com/linuxserver/docker-lidarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-lidarr/pkgs/container/lidarr](https://github.com/linuxserver/docker-lidarr/pkgs/container/lidarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
