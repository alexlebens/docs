---
title: Karakeep
description: >-
    Karakeep is a self-hostable bookmark-everything app with a touch of AI for the data hoarders out there.
icon: simple/karakeep
---

<h1 align="center">Karakeep</h1>

<figure markdown="span">
  ![Karakeep](/images/logos/karakeep.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Karakeep](/images/logos/karakeep-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hostable bookmark-everything app with a touch of AI for the data hoarders out there.</figcaption>
</figure>

<div align="center">
  <a href="https://karakeep.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://karakeep.alexlebens.dev" class="md-button md-button--app">Karakeep</a>
</div>

</br>

## Notes

Used to be called 'Hoarder', new name is better. It works as a much more featured bookmarks manager than one built into a browser.

Connect to [Ollama](./ollama/) for using AI to generate the tags.
Bookmark assets and screenshots are stored on dedicated in-cluster Tier B Garage S3 (`karakeep-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `22m` CPU / `570Mi` Memory                                                                                   |
| **Storage Requested**  | 20Gi Total &mdash; `20Gi` (ceph-block)                                                                       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`karakeep.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)                 |
| **Object Storage**     | Dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md) `b.s3.alexlebens.dev`) with multi-tier replication |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                               |

## Schedules & Backups

| Job Type                  | Schedule      |
| ------------------------- | ------------- |
| S3 Backups (Backblaze B2) | `0 2 * * 5`   |
| S3 Backups (Raspberry Pi) | `30 2 * * 5`  |
| S3 Backups (Synology NAS) | `20 3 * * *`  |
| VolSync Backups           | `40 10 * * 5` |
| VolSync Backups           | `40 9 * * 5`  |
| VolSync Backups           | `5 9 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.33.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/karakeep)
- **App Sources:**
    - [github.com/karakeep-app/karakeep](https://github.com/karakeep-app/karakeep)
    - [github.com/jlandure/alpine-chrome](https://github.com/jlandure/alpine-chrome)
    - [github.com/karakeep-app/karakeep/pkgs/container/karakeep](https://github.com/karakeep-app/karakeep/pkgs/container/karakeep)
    - [console.cloud.google.com/artifacts/docker/zenika-hub/us/gcr.io/alpine-chrome](https://console.cloud.google.com/artifacts/docker/zenika-hub/us/gcr.io/alpine-chrome)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
