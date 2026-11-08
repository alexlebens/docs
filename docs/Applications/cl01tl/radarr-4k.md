---
title: Radarr 4K
description: >-
    Radarr 4K is a dedicated Radarr instance for managing 4K / Ultra-HD movie collections.
icon: simple/radarr
---

<h1 align="center">Radarr 4K</h1>

<figure markdown="span">
  ![Radarr 4K](/images/logos/radarr.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Radarr 4K](/images/logos/radarr-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Radarr 4K movie collection manager for Ultra-HD releases.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyfbbwz9dkwb?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://radarr-4k.alexlebens.dev" class="md-button md-button--app">Radarr 4K</a>
</div>

</br>

## Notes

Radarr 4K is an independent instance of [Radarr](./radarr.md) dedicated exclusively to tracking, downloading, and managing 4K UHD and HDR high-bitrate movie releases. Separating 4K content into an independent instance prevents quality profile crossover with standard 1080p media and isolates the distinct disk footprint and bandwidth requirements of UHD media. Direct requests are orchestrated upstream via [Seerr](./seerr.md).

The instance shares download infrastructure with [qBittorrent](./qbittorrent.md), [Prowlarr](./prowlarr.md), and [Unpackerr](./unpackerr.md), importing verified media files into `/mnt/store/media/movies-4k`. It is part of the four-instance Radarr cluster alongside [Radarr](./radarr.md), [Radarr Anime](./radarr-anime.md), and [Radarr Standup](./radarr-standup.md).

### Key Features

- **Dedicated 4K / UHD Profile Management:** Enforces strict 4K HDR, Dolby Vision, and UHD custom format scoring without impacting standard 1080p release profiles.
- **Separate Library Path:** Organizes content into `/mnt/store/media/movies-4k` to ensure Plex/Jellyfin libraries can clearly delineate 4K streams from standard streams.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for download management, with indexers managed and synchronized via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Utilizes CloudNativePG PostgreSQL databases (`radarr-4k-main` and `radarr-4k-log`) for atomic state persistence and fast query handling.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics exported via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                         |
| ---------------------- | ------------------------------------------------------------------------------- |
| **Compute (Requests)** | `37m` CPU / `506Mi` Memory                                                      |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-path), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`radarr-4k.alexlebens.dev`)                      |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                      |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                              |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                  |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 45 6 * * *` |
| VolSync Backups  | `0 10 * * 1`   |
| VolSync Backups  | `0 11 * * 1`   |
| VolSync Backups  | `5 11 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `6.4.4.10685-ls325`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/radarr-4k)
- **App Sources:**
    - [github.com/Radarr/Radarr](https://github.com/Radarr/Radarr)
    - [github.com/linuxserver/docker-radarr](https://github.com/linuxserver/docker-radarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-radarr/pkgs/container/radarr](https://github.com/linuxserver/docker-radarr/pkgs/container/radarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
