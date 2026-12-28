---
title: Sonarr
description: >-
    Sonarr is a PVR for Usenet and BitTorrent users.
icon: simple/sonarr
---

<h1 align="center">Sonarr</h1>

<figure markdown="span">
  ![Sonarr](/images/logos/sonarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A PVR for Usenet and BitTorrent users.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyfl0kkjn5sc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://sonarr.alexlebens.dev" class="md-button md-button--app">Sonarr</a>
</div>

</br>

## Notes

Sonarr is an automated television series management tool and PVR for Usenet and BitTorrent users. It monitors RSS feeds for new episodes of favorite shows, queues downloads when available, and automatically renames and organizes imported episodes. Routine requests and media discovery in the homelab are orchestrated via [Seerr](./seerr.md), minimizing direct administrative interaction.

Within the media stack, this standard HD/1080p Sonarr instance communicates with [qBittorrent](./qbittorrent.md) as its download client, [Prowlarr](./prowlarr.md) for indexer coordination, and [Unpackerr](./unpackerr.md) for archive extraction prior to moving files into `/mnt/store/media/tv`. It forms part of a three-instance Sonarr cluster alongside [Sonarr 4K](./sonarr-4k.md) and [Sonarr Anime](./sonarr-anime.md).

### Key Features

- **Automated Series Management:** Tracks television series releases, monitors episode air dates and seasons, and automatically manages episode upgrades based on defined quality profiles.
- **Download Client & Indexer Integration:** Interacts directly with [qBittorrent](./qbittorrent.md) for episode downloads, with torrent and Usenet indexers synchronized via [Prowlarr](./prowlarr.md).
- **Automated Extraction:** Coordinates with [Unpackerr](./unpackerr.md) to extract multi-part archives upon torrent completion before finalizing imports.
- **Postgres Backend:** Powered by dedicated CloudNativePG PostgreSQL databases (`sonarr-main` and `sonarr-log`) for atomic state persistence and high-performance querying.
- **Authentication & SSO:** Protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar enforcing authenticated single sign-on.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Metrics collected via `exportarr` and OAuth2-Proxy Prometheus endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `82m` CPU / `780Mi` Memory                                                         |
| **Storage Requested**  | 33Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-storage), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sonarr.alexlebens.dev`)                            |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                         |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                  |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 30 7 * * *` |
| VolSync Backups  | `45 11 * * *`  |
| VolSync Backups  | `5 10 * * 2`   |
| VolSync Backups  | `5 11 * * 2`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.20.3014-ls329`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sonarr)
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
