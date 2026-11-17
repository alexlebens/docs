---
title: Memos
description: >-
    A privacy-first, lightweight note-taking service for capturing and organizing fleeting thoughts.
icon: material/note-edit-outline
---

<h1 align="center">Memos</h1>

<figure markdown="span">
  ![Memos](/images/logos/memos.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A privacy-first, lightweight note-taking service for capturing and organizing fleeting thoughts.</figcaption>
</figure>

<div align="center">
  <a href="https://memos.alexlebens.dev" class="md-button md-button--app">Memos</a>
</div>

</br>

## Notes

Memos is a minimalist, open-source memo hub designed for quick capture, personal journaling, and lightweight knowledge management. Unlike full-featured workspace tools, it focuses on frictionless note-taking with Markdown support and a clean, distraction-free interface.

### Key Features

- **Quick Capture:** Write and publish memos instantly with Markdown formatting, tags, and visibility controls.
- **Timeline View:** Memos are displayed in a chronological stream, making it easy to browse and review past notes.
- **Tagging & Search:** Organize memos with inline `#tags` and full-text search across all notes.
- **Database:** Dedicated CloudNative-PG Postgres 18 cluster with scheduled backups to Garage.
- **Multi-Tier S3 Object Storage:** Note attachments and media stored on dedicated in-cluster Tier B Garage S3 (`memos-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Authentication:** Single Sign-On via Pocket ID OIDC, configured via a deployment-managed JSON identity provider file mounted at `/etc/secrets`.
- **AI Integration:** OpenAI-compatible LLM endpoint configured pointing to [AI Gateway](./ai-gateway.md).
- **Connectivity:** Publicly accessible via dedicated Cloudflare Tunnel and Traefik Gateway API.

## Deployed Resources

| Component              | Details                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `25m` CPU / `198Mi` Memory                                                                |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (local-path)                                                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`memos.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                            |

## Schedules & Backups

| Job Type                  | Schedule        |
| ------------------------- | --------------- |
| Postgres Backups          | `0 15 10 * * *` |
| S3 Backups (Backblaze B2) | `5 2 * * 1`     |
| S3 Backups (Raspberry Pi) | `35 2 * * 1`    |
| S3 Backups (Synology NAS) | `35 3 * * *`    |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `26.11.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/memos)
- **App Sources:**
    - [github.com/usememos/memos](https://github.com/usememos/memos)
    - [hub.docker.com/r/neosmemo/memos](https://hub.docker.com/r/neosmemo/memos)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
