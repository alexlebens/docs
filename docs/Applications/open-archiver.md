---
title: OpenArchiver
description: >-
    Self-hosted, continuous email archiving platform.
icon: material/email-fast-outline
---

<h1 align="center">OpenArchiver</h1>

<div align="center">
  <a href="https://open-archiver.alexlebens.dev" class="md-button md-button--app">OpenArchiver</a>
</div>

</br>

## Notes

OpenArchiver is an open-source, self-hosted platform for continuously archiving, indexing, and searching emails from mailbox providers. It replaces local mail client archival (e.g. Thunderbird) with an automated, resilient in-cluster service.

Key features and architecture:

- **Ingestion**: Continuous email synchronization via IMAP with Google App Passwords (`imap.gmail.com:993` via TLS).
- **Search & Indexing**: Meilisearch backend providing instant search across email subjects, headers, bodies, and attachment content.
- **Attachment Extraction**: Apache Tika sidecar container extracts text from PDFs, Office documents, and binary attachments for full-text indexing.
- **Object Storage**: Raw email message files (`.eml`) and attachments are stored directly in Garage S3 (`open-archiver-assets`).
- **Database & Cache**: Relational metadata stored in PostgreSQL (CloudNativePG), and background job queues handled by Valkey.
- **Dashboard Discovery**: Automatically surfaced on Homepage under `Tools > Background` via HTTPRoute discovery annotations.

## Deployed Resources

| Component                      | Details                                                                  |
| ------------------------------ | ------------------------------------------------------------------------ |
| **Compute (Requests)**         | `21m` CPU / `800Mi` Memory                                               |
| **Storage Requested**          | `10Gi` (ceph-block for Meilisearch) + Garage S3 (`open-archiver-assets`) |
| **Connectivity**               | HTTPRoute via traefik-gateway (`open-archiver.alexlebens.dev`)           |
| **Database / Cache**           | CloudNativePG (PostgreSQL), Valkey Cache                                 |
| **Object Storage**             | Garage S3 (`open-archiver-assets`)                                       |
| **Search / Binary Extraction** | Meilisearch (`0.39.0`), Apache Tika sidecar (`3.3.1.0`)                  |
| **Observability**              | Blackbox Probe (`http_2xx`), Meilisearch ServiceMonitor                  |

## Schedules & Backups

| Job Type              | Schedule       |
| --------------------- | -------------- |
| Email Synchronization | `0 * * * *`    |
| Postgres Backups      | `0 25 5 * * *` |
| Garage Bucket Backups | `0 0 * * *`    |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `v0.6.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/open-archiver)
- **App Sources:**
    - [github.com/LogicLabs-OU/OpenArchiver](https://github.com/LogicLabs-OU/OpenArchiver)
    - [hub.docker.com/r/logiclabshq/open-archiver](https://hub.docker.com/r/logiclabshq/open-archiver)
    - [hub.docker.com/r/apache/tika](https://hub.docker.com/r/apache/tika)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
