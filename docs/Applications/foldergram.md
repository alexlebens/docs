---
title: Foldergram
description: >-
    Local-only photo and video gallery for folders, with an Instagram-inspired browsing pattern.
icon: material/image-multiple
---

<h1 align="center">Foldergram</h1>

<figure markdown="span">
  ![Foldergram](../images/logos/foldergram.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Photo and video gallery for folders, with an Instagram-inspired browsing pattern.</figcaption>
</figure>

<div align="center">
  <a href="https://photos.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://photos.alexlebens.dev" class="md-button md-button--app">Photos</a>
</div>

</br>

## Notes

Foldergram is a local-only photo and video gallery application with an Instagram-inspired browsing pattern.

In this homelab setup, Foldergram automatically syncs photos marked as "Favorites" in Immich on a weekly schedule using a dedicated Kubernetes CronJob, displaying them in a curated feed.

Key features include:

- **Immich Favorites Sync:** Automated weekly CronJob querying the Immich API to download new favorites and prune un-favorited items.
- **Shared Gallery Storage:** CephFS volume (`ReadWriteMany`) allowing concurrent access between the web application and the sync CronJob.
- **Local Cache:** High-performance Ceph Block volume for generated thumbnails and preview derivatives.
- **Database:** SQLite database running on dedicated Ceph Block storage with VolSync scheduled replication.
- **Connectivity:** Publicly accessible via Traefik Gateway API and Cloudflare Tunnel (`cloudflared`).

## Deployed Resources

| Component              | Details                                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `12m` CPU / `252Mi` Memory                                                                                |
| **Storage Requested**  | 80Gi Total &mdash; `10Gi` (ceph-block: db), `20Gi` (ceph-block: cache), `50Gi` (ceph-filesystem: gallery) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`photos.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)                |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                            |

## Schedules & Backups

| Job Type         | Schedule      |
| ---------------- | ------------- |
| Foldergram Tasks | `0 4 * * 0`   |
| VolSync Backups  | `20 8 * * *`  |
| VolSync Backups  | `35 10 * * 3` |
| VolSync Backups  | `35 9 * * 3`  |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `v1.2.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/foldergram)
- **App Sources:**
    - [github.com/foldergram/foldergram](https://github.com/foldergram/foldergram)
    - [github.com/foldergram/foldergram/pkgs/container/foldergram](https://github.com/foldergram/foldergram/pkgs/container/foldergram)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
