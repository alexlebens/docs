---
title: Posterizarr
description: >-
    Automated artwork and native Dynamic Overlays generator for Jellyfin media libraries.
icon: material/image-auto-adjust
---

<h1 align="center">Posterizarr</h1>

<figure markdown="span">
  ![Posterizarr](/images/logos/posterizarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automated artwork and native Dynamic Overlays generator for Jellyfin media libraries.</figcaption>
</figure>

<div align="center">
  <a href="https://posterizarr.alexlebens.dev" class="md-button md-button--app">Posterizarr</a>
</div>

</br>

## Notes

Posterizarr automates the creation and management of uniform posters, season posters, backgrounds, title cards, collections, and native Dynamic Overlays for [Jellyfin](./jellyfin.md) while keeping clean source artwork untouched on disk.

### Key Features

- **Automated Artwork & Native Dynamic Overlays:** Fetches and renders posters, seasons, title cards, backgrounds, and collections via TMDb, TheTVDB, and Fanart.tv while keeping clean source assets intact on disk.
- **Direct Jellyfin Integration:** Connects internally to [Jellyfin](./jellyfin.md) (`http://jellyfin.jellyfin:8096`) for direct artwork uploads and library sync.
- **Authentication & Security:** Protected behind Pocket ID (OIDC SSO, `admin` group) via an OAuth2-Proxy sidecar with WebSocket proxying enabled (`OAUTH2_PROXY_PROXY_WEBSOCKETS=true`) for live log and event streams; containers run non-root with read-only root filesystems.
- **Persistent Storage:** Dedicated Ceph RBD volumes for configuration/databases (`posterizarr-config`, 5Gi) and generated/manual/backup artwork (`posterizarr-assets`, 20Gi).
- **Data Protection:** Multi-tier VolSync backups of `posterizarr-config` replicating to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Observability:** Monitored via internal and external Blackbox probes and OAuth2-Proxy Prometheus ServiceMonitor metrics.

### Jellyfin Setup

Jellyfin (`http://jellyfin.jellyfin:8096`), artwork provider API keys (TMDb Read Access Token / TheTVDB Project API key / optional Fanart.tv personal key), and library selections (managing `Movies`, `TV Shows`, `Anime`, `Anime Movies`, and `Stand Up`; excluding `Recordings` and `YouTube`) are configured once through the Posterizarr Web UI first-run wizard and persisted on the VolSync-backed `posterizarr-config` PVC.

## Deployed Resources

| Component              | Details                                                      |
| ---------------------- | ------------------------------------------------------------ |
| **Compute (Requests)** | `51m` CPU / `520Mi` Memory                                   |
| **Storage Requested**  | 25Gi Total &mdash; `25Gi` (ceph-block)                       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`posterizarr.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                               |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `35 10 * * *` |
| VolSync Backups | `55 10 * * 2` |
| VolSync Backups | `55 9 * * 2`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.0.12`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/posterizarr)
- **App Sources:**
    - [github.com/fscorrupt/posterizarr](https://github.com/fscorrupt/posterizarr)
    - [github.com/fscorrupt/posterizarr/pkgs/container/posterizarr](https://github.com/fscorrupt/posterizarr/pkgs/container/posterizarr)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
