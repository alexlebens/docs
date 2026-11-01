---
title: Paperless-ngx
description: >-
    A community-supported supercharged document management system; scan, index and archive all your documents.
icon: simple/paperlessngx
---

<h1 align="center">Paperless-ngx</h1>

<figure markdown="span">
  ![Paperless-ngx](/images/logos/paperless-ngx.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Paperless-ngx](/images/logos/paperless-ngx-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A community-supported supercharged document management system; scan, index and archive all your documents.</figcaption>
</figure>

<div align="center">
  <a href="https://paperless-ngx.alexlebens.dev" class="md-button md-button--app">Paperless Ngx</a>
</div>

</br>

## Notes

Paperless-ngx is an open-source document management system deployed on the `cl01tl` cluster that transforms physical documents into a searchable, organized digital archive. It ingests documents via web uploads, network shares, automated email polling, or scanning pipelines, performing optical character recognition (OCR) and automated metadata tagging.

### Key Features

- **Document Ingestion & OCR:** Ingests PDFs, images, and office documents with built-in OCR and full-text indexing powered by Gotenberg and Apache Tika sidecars.
- **AI-Powered Tagging & Search:** Integrated with the cluster's AI Gateway using OpenAI-compatible endpoints (`gemma4` LLM and `embeddinggemma-2` embeddings) alongside VectorChord vector search for semantic classification.
- **Tag-Centric Organization:** Organizes records using metadata, document types, correspondents, and custom tags rather than rigid folder hierarchies.
- **Asynchronous Task Architecture:** Uses Valkey (Redis-compatible) as an asynchronous message broker for Celery background ingestion, document indexing, and parsing tasks.
- **Dedicated Storage Topology:** Persists state across isolated Ceph block PVCs (`data`, `media`, `export`, and `consume`) backed up off-site with daily and weekly VolSync replication schedules.
- **Authentication:** Protected by Pocket ID (`AlexAuth`) OpenID Connect SSO via `django-allauth` integration with automatic user onboarding and permission mapping.
- **Observability:** Monitored via Blackbox availability probes checking internal and external endpoints, with Prometheus metrics scraped via `ServiceMonitor`.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `31m` CPU / `659Mi` Memory                                     |
| **Storage Requested**  | 17Gi Total &mdash; `17Gi` (ceph-block)                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`paperless-ngx.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                       |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 25 6 * * *` |
| VolSync Backups  | `10 10 * * *`  |
| VolSync Backups  | `15 10 * * *`  |
| VolSync Backups  | `20 10 * * *`  |
| VolSync Backups  | `25 10 * * *`  |
| VolSync Backups  | `50 10 * * 4`  |
| VolSync Backups  | `50 10 * * 5`  |
| VolSync Backups  | `50 10 * * 6`  |
| VolSync Backups  | `50 9 * * 4`   |
| VolSync Backups  | `50 9 * * 5`   |
| VolSync Backups  | `50 9 * * 6`   |
| VolSync Backups  | `55 10 * * 0`  |
| VolSync Backups  | `55 9 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.4.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/paperless-ngx)
- **App Sources:**
    - [github.com/paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
    - [github.com/gotenberg/gotenberg](https://github.com/gotenberg/gotenberg)
    - [github.com/tensorchord/VectorChord](https://github.com/tensorchord/VectorChord)
    - [github.com/paperless-ngx/paperless-ngx/pkgs/container/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx/pkgs/container/paperless-ngx)
    - [hub.docker.com/r/gotenberg/gotenberg](https://hub.docker.com/r/gotenberg/gotenberg)
    - [hub.docker.com/r/apache/tika](https://hub.docker.com/r/apache/tika)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
