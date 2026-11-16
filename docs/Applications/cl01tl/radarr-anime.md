---
title: Radarr Anime
description: >-
    Radarr Anime is a dedicated Radarr instance for managing anime movie releases.
icon: simple/radarr
---

<h1 align="center">Radarr Anime</h1>

<figure markdown="span">
  ![Radarr Anime](/images/logos/radarr.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Radarr Anime](/images/logos/radarr-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Radarr Anime movie collection manager for Japanese animation and features.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyfbvi6nsw0e?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://radarr-anime.alexlebens.dev" class="md-button md-button--app">Radarr Anime</a>
</div>

</br>

## Notes

Radarr Anime is an independent instance of [Radarr](./radarr.md) dedicated specifically to anime feature films and anime-specific movie releases. Operating a specialized instance allows tuning custom formats, release groups, language profiles (dual audio, Japanese audio, and subtitle prioritization), and anime-focused indexers independently of standard cinema.

The instance shares download infrastructure with [qBittorrent](./qbittorrent.md), [Prowlarr](./prowlarr.md), and [Unpackerr](./unpackerr.md), importing media into `/mnt/store/media/anime-movies`. It operates alongside [Radarr](./radarr.md), [Radarr 4K](./radarr-4k.md), and [Radarr Standup](./radarr-standup.md).

### Key Features

- **Anime-Specific Quality Profiles:** Configured with custom formats and release group preferences optimized for anime releases, dual-audio preservation, and subtitle tracks.
- **Dedicated Anime Library Path:** Imports into `/mnt/store/media/anime-movies`, isolating anime films into a clean collection boundary.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for download management, with anime-specific indexers orchestrated via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Powered by dedicated CloudNativePG PostgreSQL databases (`radarr-anime-main` and `radarr-anime-log`) for rock-solid transaction stability.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                         |
| ---------------------- | ------------------------------------------------------------------------------- |
| **Compute (Requests)** | `32m` CPU / `410Mi` Memory                                                      |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-path), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`radarr-anime.alexlebens.dev`)                   |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                      |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                              |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                  |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 55 6 * * *` |
| VolSync Backups  | `0 10 * * 2`   |
| VolSync Backups  | `0 11 * * 2`   |
| VolSync Backups  | `10 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `6.4.4.10685-ls327`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/radarr-anime)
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
