---
title: Radarr
description: >-
    Radarr is a movie collection manager for Usenet and BitTorrent users.
icon: simple/radarr
---

<h1 align="center">Radarr</h1>

<figure markdown="span">
  ![Radarr](/images/logos/radarr.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Radarr](/images/logos/radarr-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Radarr</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyf9176vf28d?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://radarr.alexlebens.dev" class="md-button md-button--app">Radarr</a>
</div>

</br>

## Notes

Should rarely be access, manage through [Seerr](./seerr/)

Connects to [qbittorrent](./qbittorrent) with support from [prowlarr](./prowlarr) and [unpackerr](./unpackerr).

4 separate instances for different media types.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `600Mi` Memory                                |
| **Storage Requested**  | 21Gi Total &mdash; `20Gi` (ceph-block), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`radarr.alexlebens.dev`)    |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                 |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard          |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 40 6 * * *` |
| VolSync Backups  | `0 10 * * 0`   |
| VolSync Backups  | `0 11 * * *`   |
| VolSync Backups  | `0 11 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `6.4.4.10685-ls324`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/radarr)
- **App Sources:**
    - [github.com/Radarr/Radarr](https://github.com/Radarr/Radarr)
    - [github.com/linuxserver/docker-radarr](https://github.com/linuxserver/docker-radarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-radarr/pkgs/container/radarr](https://github.com/linuxserver/docker-radarr/pkgs/container/radarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
