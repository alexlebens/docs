---
title: Houndarr
description: >-
    Automated missing-media search for your *arr stack. Small batches. Polite intervals. Zero indexer abuse.
icon: material/image-search
---

<h1 align="center">Houndarr</h1>

<figure markdown="span">
  ![Houndarr](/images/logos/houndarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automated missing-media search for your *arr stack. Small batches. Polite intervals. Zero indexer abuse.</figcaption>
</figure>

<div align="center">
  <a href="https://houndarr.alexlebens.dev" class="md-button md-button--app">Houndarr</a>
</div>

</br>

## Notes

Houndarr automates background searches for missing and cut-off unmet media across Servarr applications ([Radarr](./radarr.md), [Sonarr](./sonarr.md), [Lidarr](./lidarr.md)).

Manages automatic upgrades and searches for content in the Servarr apps. Designed as a "set and forget" service running continuously in small batches with polite intervals to avoid indexer rate limits and API abuse.

### Key Features

- **Automated Media Hunting:** Periodically queries connected Servarr instances to identify missing episodes, tracks, and movies, queuing incremental search requests at polite intervals.
- **Indexer Rate Limiting:** Enforces strict burst protection and request spacing to prevent rate limiting or bans from upstream indexers and Usenet/torrent trackers.
- **Authentication & Security:** Fronted by OAuth2-Proxy sidecar integrating Pocket ID (OIDC SSO) for authenticated web UI management.
- **Persistent Storage:** Application configuration and search states stored on high-performance Ceph block storage (`houndarr-config`).
- **Data Protection:** Multi-tier scheduled backups orchestrated by VolSync replicating configuration snapshots to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Observability:** Synthetic uptime monitoring via internal and external Blackbox probes and health endpoints.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `6m` CPU / `190Mi` Memory                                 |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`houndarr.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                        |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `40 10 * * 2` |
| VolSync Backups | `40 9 * * 2`  |
| VolSync Backups | `50 8 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.13.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/houndarr)
- **App Sources:**
    - [github.com/av1155/houndarr](https://github.com/av1155/houndarr)
    - [github.com/av1155/houndarr/pkgs/container/houndarr](https://github.com/av1155/houndarr/pkgs/container/houndarr)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
