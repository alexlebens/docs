---
title: Sonarr Anime
description: >-
    Sonarr Anime is a dedicated Sonarr instance for managing anime television series.
icon: simple/sonarr
---

<h1 align="center">Sonarr Anime</h1>

<figure markdown="span">
  ![Sonarr Anime](/images/logos/sonarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Sonarr Anime television series manager for Japanese animation and serials.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyfml6krocgb?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://sonarr-anime.alexlebens.dev" class="md-button md-button--app">Sonarr Anime</a>
</div>

</br>

## Notes

Sonarr Anime is an independent instance of [Sonarr](./sonarr.md) tailored specifically for anime television series, simulcasts, and season-based Japanese animated shows. Operating a dedicated anime instance accommodates absolute episode numbering, anime release group tagging, and audio/subtitle preferences without altering standard television naming conventions. Routine requests are managed upstream via [Seerr](./seerr.md).

The instance shares download infrastructure with [qBittorrent](./qbittorrent.md), [Prowlarr](./prowlarr.md), and [Unpackerr](./unpackerr.md), importing media into `/mnt/store/media/anime-shows`. It operates alongside [Sonarr](./sonarr.md) and [Sonarr 4K](./sonarr-4k.md).

### Key Features

- **Anime-Specific Series Management:** Configured to handle absolute episode numbering, standard seasons, and anime release groups with customized score rankings.
- **Dual-Audio & Subtitle Scoring:** Prioritizes dual-audio releases, original Japanese audio tracks, and high-quality fan subbing groups.
- **Dedicated Library Path:** Moves completed episodes into `/mnt/store/media/anime-shows`, maintaining clean separation from western TV series.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for episode downloads, with anime-specific indexers synchronized via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Powered by dedicated CloudNativePG PostgreSQL databases (`sonarr-anime-main` and `sonarr-anime-log`) for atomic state persistence and high-performance querying.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `47m` CPU / `570Mi` Memory                                                         |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-storage), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sonarr-anime.alexlebens.dev`)                      |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                         |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                     |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 40 7 * * *` |
| VolSync Backups  | `5 10 * * 4`   |
| VolSync Backups  | `5 11 * * 4`   |
| VolSync Backups  | `55 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.20.3014-ls329`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sonarr-anime)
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
