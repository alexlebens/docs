---
title: AFFiNE
description: >-
    An open-source, all-in-one workspace for notes, whiteboards, docs, and knowledge management.
icon: material/notebook-edit-outline
---

<h1 align="center">AFFiNE</h1>

<figure markdown="span">
  ![AFFiNE](../images/logos/affine.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![AFFiNE](../images/logos/affine-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open-source, all-in-one workspace for notes, whiteboards, docs, and knowledge management.</figcaption>
</figure>

<div align="center">
  <a href="https://affine.alexlebens.dev" class="md-button md-button--app">Affine</a>
</div>

</br>

## Notes

AFFiNE combines docs, whiteboards, and database views into an integrated, offline-first, privacy-focused workspace.

Key features:

- True canvas and document duality: switch between linear writing and infinite whiteboard canvas seamlessly.
- S3 Object Storage backed by in-cluster Garage S3 (`garage-bucket-affine-assets`) with replication to Backblaze.
- PostgreSQL database powered by CloudNativePG with `pgvector` (`VectorChord`) enabling semantic search and document embeddings.
- AI Copilot integration configured with internal cluster access for LiteLLM router (`http://ollama-router.ollama:11434/v1`).
- SSO authentication via Pocket ID OIDC integration.

## Deployed Resources

| Component              | Details                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `500Mi` Memory                                                                |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block: storage), Garage S3 Object Storage (`affine-assets`) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`affine.alexlebens.dev`)                                   |
| **Database / Cache**   | CloudNativePG (PostgreSQL with `pgvector`), Valkey Cache                                  |
| **Object Storage**     | Garage S3 (`affine-assets`)                                                               |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                      |
| **AI / Copilot**       | LiteLLM Router (`http://ollama-router.ollama:11434/v1`)                                   |
| **Observability**      | Blackbox Probe (`/api/health`)                                                            |

## Schedules & Backups

| Job Type         | Schedule      |
| ---------------- | ------------- |
| Postgres Backups | `0 0 5 * * *` |
| Affine Tasks     | `0 0 * * *`   |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `v0.27.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/affine)
- **App Sources:**
    - [affine.pro](https://affine.pro)
    - [github.com/toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
    - [github.com/tensorchord/VectorChord](https://github.com/tensorchord/VectorChord)
    - [hub.docker.com/\_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
