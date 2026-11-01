---
title: qBittorrent
description: >-
    qBittorrent is a bittorrent client programmed in C++ / Qt that uses libtorrent.
icon: simple/qbittorrent
---

<h1 align="center">qBittorrent</h1>

<figure markdown="span">
  ![qBittorrent](/images/logos/qbittorrent.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A bittorrent client programmed in C++ / Qt that uses libtorrent.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyf6ipd6eiob?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://qbittorrent.alexlebens.dev" class="md-button md-button--app">Qbittorrent</a>
  <a href="https://qui.alexlebens.dev" class="md-button md-button--app">Qui</a>
</div>

</br>

## Notes

Runs behind [gluetun](https://github.com/qdm12/gluetun).

Both [qbit-manage](https://github.com/StuffAnThings/qbit_manage) and [qui](https://github.com/autobrr/qui) running alongside to automate management of the files. Both of these have dramatically reduced time spent maintaining this.

## Deployed Resources

| Component              | Details                                                                                                |
| ---------------------- | ------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `532m` CPU / `2.8Gi` Memory                                                                            |
| **Storage Requested**  | 4Gi Total &mdash; `1Gi` (ceph-block), `1Gi` (ceph-filesystem), `2Gi` (nfs-client)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`qbittorrent.alexlebens.dev, qui.alexlebens.dev`), Gluetun VPN (Airvpn) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                                      |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `50 10 * * *` |
| VolSync Backups | `55 10 * * *` |
| VolSync Backups | `55 10 * * 5` |
| VolSync Backups | `55 10 * * 6` |
| VolSync Backups | `55 9 * * 5`  |
| VolSync Backups | `55 9 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `5.2.3_v2.0.13-ls466`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/qbittorrent)
- **App Sources:**
    - [github.com/qbittorrent/qBittorrent](https://github.com/qbittorrent/qBittorrent)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [github.com/esanchezm/prometheus-qbittorrent-exporter](https://github.com/esanchezm/prometheus-qbittorrent-exporter)
    - [github.com/StuffAnThings/qbit_manage](https://github.com/StuffAnThings/qbit_manage)
    - [github.com/caronc/apprise](https://github.com/caronc/apprise)
    - [github.com/autobrr/qui](https://github.com/autobrr/qui)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-qbittorrent/pkgs/container/qbittorrent](https://github.com/linuxserver/docker-qbittorrent/pkgs/container/qbittorrent)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [hub.docker.com/r/esanchezm/prometheus-qbittorrent-exporter](https://hub.docker.com/r/esanchezm/prometheus-qbittorrent-exporter)
    - [github.com/stuffanthings/qbit_manage/pkgs/container/qbit_manage](https://github.com/stuffanthings/qbit_manage/pkgs/container/qbit_manage)
    - [github.com/caronc/apprise-api/pkgs/container/apprise](https://github.com/caronc/apprise-api/pkgs/container/apprise)
    - [github.com/autobrr/qui/pkgs/container/qui](https://github.com/autobrr/qui/pkgs/container/qui)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
