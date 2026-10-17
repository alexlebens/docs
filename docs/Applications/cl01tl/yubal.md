---
title: Yubal
description: >-
    Self-hosted YouTube Music downloader. Tags, organizes, and keeps playlists in sync.
icon: material/music-box
---

<h1 align="center">Yubal</h1>

<figure markdown="span">
  ![Yubal](/images/logos/yubal.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted YouTube Music downloader. Tags, organizes, and keeps playlists in sync.</figcaption>
</figure>

<div align="center">
  <a href="https://yubal.alexlebens.dev" class="md-button md-button--app">Yubal</a>
</div>

</br>

## Notes

Places music into [Navidrome](./navidrome/)

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `200Mi` Memory                               |
| **Storage Requested**  | 2Gi Total &mdash; `1Gi` (ceph-block), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`yubal.alexlebens.dev`)   |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `10 10 * * 5` |
| VolSync Backups | `10 11 * * 5` |
| VolSync Backups | `35 12 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.10.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/yubal)
- **App Sources:**
    - [github.com/guillevc/yubal](https://github.com/guillevc/yubal)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
