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
  <a href="https://art.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://art.alexlebens.dev" class="md-button md-button--app">Art</a>
</div>

</br>

## Notes

Setup to provide all the collections of public domain images I have. Mostly from various art museums.

## Deployed Resources

| Component              | Details                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `220Mi` Memory                                                                    |
| **Storage Requested**  | 512Gi Total &mdash; `10Gi` (ceph-block), `2Gi` (nfs-client), `500Gi` (synology-iscsi-delete) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`art.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)      |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                               |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `20 8 * * *`  |
| VolSync Backups | `35 10 * * 3` |
| VolSync Backups | `35 9 * * 3`  |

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
