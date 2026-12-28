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

Lidarr is an automated music collection manager designed for Usenet and BitTorrent users. It monitors multiple RSS feeds for new tracks and albums from favorite artists, automatically grabbing, sorting, and renaming downloaded files.

Within the homelab media stack, Lidarr integrates with [qBittorrent](./qbittorrent.md) and [slskd](./slskd.md) as download clients, indexers orchestrated via [Prowlarr](./prowlarr.md), post-processing extraction through [Unpackerr](./unpackerr.md), and automated backlog hunting via [Houndarr](./houndarr.md). The deployment runs on the LinuxServer `nightly` image branch to support custom community plugins and extensions.

### Key Features

- **Automated Music Management:** Monitors artist discographies, queues automated album grabs, and tags/renames imported audio tracks.
- **Download Client Integration:** Routes downloads through torrent ([qBittorrent](./qbittorrent.md)) and Soulseek ([slskd](./slskd.md)) downloaders with support from [Prowlarr](./prowlarr.md).
- **Postgres Backend:** Utilizes CloudNativePG PostgreSQL (`lidarr-main` and `lidarr-log` databases) for fast, reliable metadata querying and concurrency.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes and the `Lidarr` Grafana dashboard (`applications` folder).

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `52m` CPU / `1.0Gi` Memory                                                         |
| **Storage Requested**  | 23Gi Total &mdash; `10Gi` (ceph-block), `12Gi` (local-storage), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`lidarr.alexlebens.dev`)                            |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                         |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                  |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 50 5 * * *` |
| VolSync Backups  | `25 9 * * *`   |
| VolSync Backups  | `45 10 * * 2`  |
| VolSync Backups  | `45 9 * * 2`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.0-nightly`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/lidarr)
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
