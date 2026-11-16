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

Radarr is an automated movie collection manager and PVR for Usenet and BitTorrent users. It monitors RSS feeds for new movies, tracks releases, and automatically grabs, downloads, and renames video files once available. In the homelab architecture, routine requests and user discovery are handled upstream via [Seerr](./seerr.md), minimizing direct interaction with the Radarr interface.

Within the media processing stack, this standard HD/1080p Radarr instance coordinates with [qBittorrent](./qbittorrent.md) as the download client, [Prowlarr](./prowlarr.md) for automated indexer sync, and [Unpackerr](./unpackerr.md) for post-download archive extraction before importing media into `/mnt/store/media/movies`. It operates as part of a four-instance Radarr topology alongside [Radarr 4K](./radarr-4k.md), [Radarr Anime](./radarr-anime.md), and [Radarr Standup](./radarr-standup.md).

### Key Features

- **Automated Movie Management:** Tracks movie releases, monitors watchlists and RSS feeds, and automatically renames and organizes downloads into standard library folder hierarchies.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for download management, with indexers managed and synchronized via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Powered by dedicated CloudNativePG PostgreSQL databases (`radarr-main` and `radarr-log`) for improved performance and atomic metadata storage.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                         |
| ---------------------- | ------------------------------------------------------------------------------- |
| **Compute (Requests)** | `152m` CPU / `775Mi` Memory                                                     |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-path), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`radarr.alexlebens.dev`)                         |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                      |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                              |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                               |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 45 6 * * *` |
| VolSync Backups  | `0 10 * * 0`   |
| VolSync Backups  | `0 11 * * *`   |
| VolSync Backups  | `0 11 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `6.4.4.10685-ls326`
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
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
