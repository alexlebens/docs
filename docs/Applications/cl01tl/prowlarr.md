---
title: Prowlarr
description: >-
    Prowlarr is an indexer manager/proxy built on the popular *arr .net/reactjs base stack to integrate with your various PVR apps, supporting management of both Torrent Trackers and Usenet Indexers.
icon: material/transit-connection-variant
---

<h1 align="center">Prowlarr</h1>

<figure markdown="span">
  ![Prowlarr](/images/logos/prowlarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An indexer manager/proxy built on the popular *arr .net/reactjs base stack to integrate with your various PVR apps, supporting management of both Torrent Trackers and Usenet Indexers.</figcaption>
</figure>

<div align="center">
  <a href="https://prowlarr.alexlebens.dev" class="md-button md-button--app">Prowlarr</a>
</div>

</br>

## Notes

Manages and automates configuration of trackers for the Servarr instances.

Setup once here and all the others work.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `200Mi` Memory                                |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`prowlarr.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                        |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `45 10 * * *` |
| VolSync Backups | `55 10 * * 4` |
| VolSync Backups | `55 9 * * 4`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.7.0.5723-ls166`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/prowlarr)
- **App Sources:**
    - [github.com/Prowlarr/Prowlarr](https://github.com/Prowlarr/Prowlarr)
    - [github.com/linuxserver/docker-prowlarr](https://github.com/linuxserver/docker-prowlarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-prowlarr/pkgs/container/prowlarr](https://github.com/linuxserver/docker-prowlarr/pkgs/container/prowlarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
