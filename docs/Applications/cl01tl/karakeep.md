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
  <a href="https://karakeep.alexlebens.dev/signin" class="md-button md-button--app">Karakeep</a>
  <a href="https://karakeep.alexlebens.dev" class="md-button md-button--app">Karakeep</a>
</div>

</br>

## Notes

Karakeep (formerly Hoarder) is a self-hostable bookmark-everything app designed for data hoarders. It provides advanced bookmark management, full-text search, and automated tagging and summaries.

### Key Features

- **Bookmark Management:** Full-featured bookmark manager supporting links, notes, images, and PDF archiving with Chrome headless page rendering.
- **AI Tagging & OCR:** Connects to [AI Gateway](./ai-gateway.md) to automatically generate descriptive tags and summaries for clipped content with OCR extraction.
- **Enhanced Search:** Powered by Meilisearch with vector store and vector search enabled for fast, typo-tolerant full-text search.
- **Multi-Tier S3 Storage:** Bookmark assets and screenshots are stored on dedicated in-cluster Tier B Garage S3 (`karakeep-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Authentication:** Protected behind Pocket ID (OIDC SSO) with password authentication disabled.
- **Observability:** Monitored via Prometheus ServiceMonitor endpoints for Karakeep, Meilisearch, and Cloudflared, custom Meilisearch alerting rules, and internal/external Blackbox availability probes.

## Deployed Resources

| Component              | Details                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `28m` CPU / `770Mi` Memory                                                                   |
| **Storage Requested**  | 20Gi Total &mdash; `20Gi` (ceph-block)                                                       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`karakeep.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                               |

## Schedules & Backups

| Job Type                  | Schedule      |
| ------------------------- | ------------- |
| S3 Backups (Backblaze B2) | `0 2 * * 5`   |
| S3 Backups (Raspberry Pi) | `30 2 * * 5`  |
| S3 Backups (Synology NAS) | `20 3 * * *`  |
| VolSync Backups           | `10 9 * * *`  |
| VolSync Backups           | `40 10 * * 6` |
| VolSync Backups           | `40 9 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.35.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/karakeep)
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
