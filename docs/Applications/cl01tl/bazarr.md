---
title: Bazarr
description: >-
    Bazarr is a companion application to Sonarr and Radarr. It manages and downloads subtitles based on your requirements.
icon: material/subtitles
---

<h1 align="center">Bazarr</h1>

<figure markdown="span">
  ![Bazarr](/images/logos/bazarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A companion application to Sonarr and Radarr. It manages and downloads subtitles based on your requirements.</figcaption>
</figure>

<div align="center">
  <a href="https://bazarr.alexlebens.dev" class="md-button md-button--app">Bazarr</a>
</div>

</br>

## Notes

Bazarr manages and automates subtitle downloads for media indexed across the homelab's [Sonarr](./sonarr/) and [Radarr](./radarr/) instances. It monitors existing video files and automatically fetches matching subtitle tracks based on preferred languages, providers, and audio sync requirements.

### Key Architecture & Workloads

- **Subtitle Automation**: Interacts with the APIs of [Sonarr](./sonarr/) and [Radarr](./radarr/) to detect new media releases and missing subtitle tracks, saving subtitle files directly alongside media assets.
- **Media Storage & Mounts**: Homelab media libraries are mounted from NFS (`bazarr-nfs-storage`) at `/mnt/store` for subtitle file management, while application configuration and SQLite state reside on a 5Gi `ceph-block` PVC mounted at `/config`.
- **Authentication & Security**: Protected by an `oauth2-proxy` sidecar integrated with [Pocket ID](./pocket-id-operator/) (OIDC SSO), restricting access to members of the `admin` group.
- **Multi-Tier State Protection**: Configuration and SQLite database state (`/config`) are backed up via [VolSync](./volsync.md) replicating across Tier A (daily local), Tier C (weekly NAS), and Tier D (weekly Backblaze B2).
- **Observability & Metrics**: Runs an [exportarr](https://github.com/onedr0p/exportarr) sidecar exposing Prometheus metrics on port 9792 alongside OAuth2 Proxy metrics on port 44180, monitored via a `ServiceMonitor` with a dedicated Grafana dashboard and probed continuously via Blackbox probes.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `250Mi` Memory                                 |
| **Storage Requested**  | 6Gi Total &mdash; `5Gi` (ceph-block), `1Gi` (nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`bazarr.alexlebens.dev`)    |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, Grafana Dashboard, ServiceMonitor          |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `0 8 * * *`   |
| VolSync Backups | `30 10 * * 6` |
| VolSync Backups | `30 9 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `vv1.6.2-ls366`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/bazarr)
- **App Sources:**
    - [github.com/morpheus65535/bazarr](https://github.com/morpheus65535/bazarr)
    - [github.com/linuxserver/docker-bazarr](https://github.com/linuxserver/docker-bazarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-bazarr/pkgs/container/bazarr](https://github.com/linuxserver/docker-bazarr/pkgs/container/bazarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
