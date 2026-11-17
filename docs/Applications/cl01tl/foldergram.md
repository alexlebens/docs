---
title: Foldergram
description: >-
    Local-only photo and video gallery for folders, with an Instagram-inspired browsing pattern.
icon: material/image-multiple
---

<h1 align="center">Foldergram</h1>

<figure markdown="span">
  ![Foldergram](/images/logos/foldergram.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Photo and video gallery for folders, with an Instagram-inspired browsing pattern.</figcaption>
</figure>

<div align="center">
  <a href="https://photos.alexlebens.dev" class="md-button md-button--primary">Photos</a>
  <a href="https://photos.alexlebens.dev" class="md-button md-button--app">Photos</a>
</div>

</br>

## Notes

Foldergram is a local-only photo and video gallery application with an Instagram-inspired browsing pattern.

In this homelab setup, Foldergram automatically syncs photos marked as "Favorites" in Immich on a weekly schedule using a dedicated Kubernetes CronJob, displaying them in a curated feed.

### Key Features

- **Immich Favorites Sync:** Automated weekly CronJob querying the Immich API to download new favorites and prune un-favorited items.
- **Shared Gallery Storage:** CephFS volume (`ReadWriteMany`) allowing concurrent access between the web application and the sync CronJob.
- **Local Cache:** High-performance Ceph Block volume for generated thumbnails and preview derivatives.
- **Database:** SQLite database running on dedicated Ceph Block storage with VolSync scheduled replication.
- **Connectivity:** Publicly accessible via Traefik Gateway API and Cloudflare Tunnel (`cloudflared`).

### Immich Sync Script Overview (`sync.py`)

A custom Python script mounted via ConfigMap handles continuous, idempotent synchronization between Immich and Foldergram:

- **Paginated Discovery:** Queries Immich's `POST /api/search/metadata` with `isFavorite: true`, iterating across all pages (250 items/page) to fetch the entire favorites catalog.
- **Idempotent Storage & Indexing:** Maintains a local hidden index file (`.foldergram-index.json`) inside `/gallery/Favorites/` that records which Immich `asset_id` corresponds to which filename on disk. This prevents re-downloading existing images and enables tracking un-favorited or deleted files.
- **Safe Naming & Atomic Writes:** Sanitizes the original filename (`<originalFileName>.<ext>`) with collision suffixes if duplicates exist, downloading via temporary files (`.tmp`) before atomic rename. Image formats not natively supported by Foldergram (such as RAW `.arw` files) are fetched from Immich's `/assets/{id}/thumbnail?size=fullsize` endpoint and saved as `.jpg`.
- **Automatic Pruning:** When `PRUNE_DELETED: "true"`, any previously synced photos that were un-favorited or deleted in Immich are automatically removed from the CephFS gallery.
- **Post-Sync Scan Trigger:** Notifies Foldergram (`http://foldergram.foldergram:80`) upon detecting changes to trigger instant library re-indexing.

## Deployed Resources

| Component              | Details                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `160Mi` Memory                                                                 |
| **Storage Requested**  | 80Gi Total &mdash; `30Gi` (ceph-block), `50Gi` (ceph-filesystem)                           |
| **Connectivity**       | HTTPRoute via traefik-gateway (`photos.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                             |

## Schedules & Backups

| Job Type         | Schedule      |
| ---------------- | ------------- |
| Foldergram Tasks | `0 4 * * 0`   |
| VolSync Backups  | `20 8 * * *`  |
| VolSync Backups  | `35 10 * * 3` |
| VolSync Backups  | `35 9 * * 3`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.3.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/foldergram)
- **App Sources:**
    - [github.com/foldergram/foldergram](https://github.com/foldergram/foldergram)
    - [github.com/foldergram/foldergram/pkgs/container/foldergram](https://github.com/foldergram/foldergram/pkgs/container/foldergram)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
