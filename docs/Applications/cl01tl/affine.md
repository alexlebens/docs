---
title: AFFiNE
description: >-
    An open-source, all-in-one workspace for notes, whiteboards, docs, and knowledge management.
icon: material/notebook-edit-outline
---

<h1 align="center">AFFiNE</h1>

<figure markdown="span">
  ![AFFiNE](/images/logos/affine.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![AFFiNE](/images/logos/affine-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open-source, all-in-one workspace for notes, whiteboards, docs, and knowledge management.</figcaption>
</figure>

<div align="center">
  <a href="https://affine.alexlebens.dev" class="md-button md-button--app">Affine</a>
</div>

</br>

## Notes

AFFiNE combines docs, whiteboards, and database views into an integrated, offline-first, privacy-focused workspace.

I've migrated to this from Capactiies to store long term notes and planning docs for personal use.

### Key Features

- True canvas and document duality: switch between linear writing and infinite whiteboard canvas seamlessly.
- S3 Object Storage backed by in-cluster dedicated Garage S3 (`affine-assets` on [`garage-b`](garage-b.md)) with automated multi-tier replication.
- PostgreSQL database powered by CloudNativePG with `pgvector` (`VectorChord`) enabling semantic search and document embeddings.
- AI Copilot integration configured with internal cluster access via [AI Gateway](./ai-gateway.md).
- SSO authentication via Pocket ID OIDC integration.

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `61m` CPU / `569Mi` Memory                                    |
| **Storage Requested**  | 14Gi Total &mdash; `1Gi` (ceph-block), `13Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`affine.alexlebens.dev`)       |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                      |
| **Authentication**     | Pocket ID (OIDC SSO)                                          |
| **Observability**      | Blackbox Probe, ServiceMonitor                                |

## Schedules & Backups

| Job Type          | Schedule      |
| ----------------- | ------------- |
| Postgres Backups  | `0 0 5 * * *` |
| S3 Bucket Backups | `0 2 * * 0`   |
| S3 Bucket Backups | `0 3 * * *`   |
| S3 Bucket Backups | `30 2 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.27.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/affine)
- **App Sources:**
    - [affine.pro](https://affine.pro)
    - [github.com/toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
    - [github.com/tensorchord/VectorChord](https://github.com/tensorchord/VectorChord)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
