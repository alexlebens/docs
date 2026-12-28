---
title: Sonarr 4K
description: >-
    Sonarr 4K is a dedicated Sonarr instance for managing 4K / Ultra-HD television series.
icon: simple/sonarr
---

<h1 align="center">Sonarr 4K</h1>

<figure markdown="span">
  ![Sonarr 4K](/images/logos/sonarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Sonarr 4K television series manager for Ultra-HD releases.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyflz3zkglcc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://sonarr-4k.alexlebens.dev" class="md-button md-button--app">Sonarr 4K</a>
</div>

</br>

## Notes

Sonarr 4K is an independent instance of [Sonarr](./sonarr.md) dedicated exclusively to tracking, downloading, and managing 4K UHD and HDR television series and episodes. Maintaining an independent instance for 4K TV content ensures high-bitrate Ultra-HD episodes are stored separately and prevents automated upgrade profiles from overwriting standard 1080p media files. User requests are handled upstream via [Seerr](./seerr.md).

The instance shares download infrastructure with [qBittorrent](./qbittorrent.md), [Prowlarr](./prowlarr.md), and [Unpackerr](./unpackerr.md), importing media into `/mnt/store/media/tv-4k`. It operates as part of the three-instance Sonarr cluster alongside [Sonarr](./sonarr.md) and [Sonarr Anime](./sonarr-anime.md).

### Key Features

- **Dedicated 4K / UHD Episode Scoring:** Enforces strict 4K HDR, Dolby Vision, and HEVC custom formats specifically calibrated for television broadcasts and web releases.
- **Separate Library Path:** Organizes content into `/mnt/store/media/tv-4k`, isolating large 4K files from standard 1080p television libraries.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for episode downloads, with torrent and Usenet indexers synchronized via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Powered by dedicated CloudNativePG PostgreSQL databases (`sonarr-4k-main` and `sonarr-4k-log`) for atomic state persistence and high-performance querying.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `37m` CPU / `370Mi` Memory                                                         |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-storage), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sonarr-4k.alexlebens.dev`)                         |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                         |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                     |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 35 7 * * *` |
| VolSync Backups  | `5 10 * * 3`   |
| VolSync Backups  | `5 11 * * 3`   |
| VolSync Backups  | `50 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.20.3014-ls329`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sonarr-4k)
- **App Sources:**
    - [github.com/Sonarr/Sonarr](https://github.com/Sonarr/Sonarr)
    - [github.com/linuxserver/docker-sonarr](https://github.com/linuxserver/docker-sonarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-sonarr/pkgs/container/sonarr](https://github.com/linuxserver/docker-sonarr/pkgs/container/sonarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
