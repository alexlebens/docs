---
title: Outline
description: >-
    A fast, collaborative, knowledge base for your team built using React and Node.js.
icon: simple/outline
---

<h1 align="center">Outline</h1>

<figure markdown="span">
  ![Outline](/images/logos/outline.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A fast, collaborative, knowledge base for your team built using React and Node.js.</figcaption>
</figure>

<div align="center">
  <a href="https://outline.alexlebens.dev" class="md-button md-button--app">Outline</a>
</div>

</br>

## Notes

A fast, collaborative team knowledge base and wiki built using React and Node.js.

### Key Features

- **Document Collaboration & Editing:** Fast, markdown-compatible rich text editing with real-time multiplayer support.
- **Authentication:** Protected behind Pocket ID via native OIDC SSO.
- **Storage Topology:** Document attachments, avatars, and file uploads are stored on dedicated in-cluster Tier B Garage S3 (`outline-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Caching & Database:** Backed by CloudNativePG (PostgreSQL) and Valkey for high-performance session and collaboration state.

## Deployed Resources

| Component              | Details                                                                                     |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `61m` CPU / `467Mi` Memory                                                                  |
| **Storage Requested**  | 13Gi Total &mdash; `1Gi` (ceph-block), `12Gi` (local-path)                                  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`outline.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                    |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                        |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                              |

## Schedules & Backups

| Job Type          | Schedule        |
| ----------------- | --------------- |
| Postgres Backups  | `0 10 15 * * *` |
| S3 Bucket Backups | `35 2 * * 4`    |
| S3 Bucket Backups | `40 3 * * *`    |
| S3 Bucket Backups | `5 2 * * 4`     |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.12.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/outline)
- **App Sources:**
    - [github.com/outline/outline](https://github.com/outline/outline)
    - [hub.docker.com/r/outlinewiki/outline](https://hub.docker.com/r/outlinewiki/outline)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
