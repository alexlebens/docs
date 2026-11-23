---
title: Seerr
description: >-
    Open-source media request and discovery manager for Jellyfin, Plex, and Emby.
icon: material/image-search-outline
---

<h1 align="center">Seerr</h1>

<figure markdown="span">
  ![Seerr](/images/logos/seerr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open-source media request and discovery manager for Jellyfin, Plex, and Emby.</figcaption>
</figure>

<div align="center">
  <a href="https://seerr.alexlebens.dev" class="md-button md-button--app">Seerr</a>
</div>

</br>

## Notes

Seerr is the central media request and discovery platform for the homelab, unifying user-facing search and automated acquisition across [Jellyfin](./jellyfin.md). It serves as the primary gateway for users to discover movies and television series, automatically delegating approved requests to downstream media management daemons.

Media requests submitted through Seerr are automatically routed to [Radarr](./radarr.md) for movies and [Sonarr](./sonarr.md) for TV shows, which in turn manage automated download tracking via [qBittorrent](./qbittorrent.md).

### Key Features

- **Media Request Management:** User-friendly frontend for searching, requesting, and tracking movies and TV shows across the media library.
- **Downstream Automation:** Automatically dispatches approved requests to [Radarr](./radarr.md), [Radarr 4K](./radarr-4k.md), [Sonarr](./sonarr.md), and [Sonarr 4K](./sonarr-4k.md).
- **Authentication:** Integrated directly with Jellyfin user accounts for seamless single-account authentication and request quota tracking.
- **Tiered Backups:** Application database and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Synthetic Blackbox probes monitor health and route availability across cluster and satellite probe runners.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `40m` CPU / `480Mi` Memory                             |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`seerr.alexlebens.dev`) |
| **Observability**      | Blackbox Probe                                         |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `5 10 * * 3`  |
| VolSync Backups | `5 11 * * 3`  |
| VolSync Backups | `50 11 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/seerr)
- **App Sources:**
    - [github.com/seerr-team/seerr](https://github.com/seerr-team/seerr)
    - [github.com/seerr-team/seerr/pkgs/container/seerr](https://github.com/seerr-team/seerr/pkgs/container/seerr)
    - [github.com/seerr-team/seerr/tree/develop/charts/seerr-chart](https://github.com/seerr-team/seerr/tree/develop/charts/seerr-chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
