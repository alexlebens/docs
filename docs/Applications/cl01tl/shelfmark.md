---
title: Shelfmark
description: >-
    Shelfmark is a self-hosted web interface for searching and downloading books and audiobooks from multiple sources.
icon: material/book-open-page-variant-outline
---

<h1 align="center">Shelfmark</h1>

<figure markdown="span">
  ![Shelfmark](/images/logos/shelfmark.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted web interface for searching and downloading books and audiobooks from multiple sources.</figcaption>
</figure>

<div align="center">
  <a href="https://shelfmark.alexlebens.dev" class="md-button md-button--app">Shelfmark</a>
</div>

</br>

## Notes

Shelfmark is an all-in-one web application for exploring, requesting, and automatically downloading ebooks and audiobooks. It integrates with external metadata providers and coordinates with upstream indexers and torrent downloaders across the media automation stack.

Once files are downloaded and processed, Shelfmark automatically categorizes and ingests books into [Grimmory](./grimmory.md) (Calibre-Web) and audiobooks into [Audiobookshelf](./audiobookshelf.md), with automated download jobs orchestrated by [qBittorrent](./qbittorrent.md) and search indexing managed via [Prowlarr](./prowlarr.md).

### Key Features

- **Universal Book & Audiobook Search:** Queries metadata providers (Open Library) and automated torrent indexers to locate book releases and audiobooks.
- **Automated Ingestion Pipelines:** Automatically organizes and dispatches downloaded releases directly into [Grimmory](./grimmory.md) and [Audiobookshelf](./audiobookshelf.md).
- **Download Client Coordination:** Connects with [qBittorrent](./qbittorrent.md) with dedicated categories for books and audiobooks.
- **Authentication & SSO:** Protected via native OpenID Connect (OIDC) authentication against Pocket ID.
- **Tiered Backups:** Application state and configuration backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Synthetic Blackbox probes monitor health and route availability across cluster and satellite probe runners.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `180Mi` Memory                                  |
| **Storage Requested**  | 4Gi Total &mdash; `1Gi` (ceph-block), `3Gi` (nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`shelfmark.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                       |
| **Observability**      | Blackbox Probe                                             |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `5 10 * * 4`  |
| VolSync Backups | `5 11 * * 4`  |
| VolSync Backups | `55 11 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.7.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/shelfmark)
- **App Sources:**
    - [github.com/calibrain/shelfmark](https://github.com/calibrain/shelfmark)
    - [github.com/calibrain/shelfmark/pkgs/container/shelfmark](https://github.com/calibrain/shelfmark/pkgs/container/shelfmark)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
