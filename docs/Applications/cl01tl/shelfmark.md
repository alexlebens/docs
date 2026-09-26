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

Uploads to [Grimmory](./grimmory/) and [Audiobookshelf](./audiobookshelf/)

Gets help from [qBittorrent](./qbittorrent/)

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `140Mi` Memory                                 |
| **Storage Requested**  | 4Gi Total &mdash; `1Gi` (ceph-block), `3Gi` (nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`shelfmark.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                       |
| **Observability**      | Blackbox Probe                                             |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `35 11 * * *` |
| VolSync Backups | `5 11 * * 0`  |
| VolSync Backups | `5 10 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.3.15`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/shelfmark)
- **App Sources:**
    - [github.com/calibrain/shelfmark](https://github.com/calibrain/shelfmark)
    - [github.com/calibrain/shelfmark/pkgs/container/shelfmark](https://github.com/calibrain/shelfmark/pkgs/container/shelfmark)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
