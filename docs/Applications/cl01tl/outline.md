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
  <a href="https://outline.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://outline.alexlebens.dev" class="md-button md-button--app">Outline</a>
</div>

</br>

## Notes

Used to use Outline in before transitioning to this docs site. Works as a kind of note-taking app.

Backup in case I want to migrate away from Capacities. I prefer the object types in Capacities, but can work too.

Document attachments and avatars are stored on dedicated in-cluster Tier B Garage S3 (`outline-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `22m` CPU / `549Mi` Memory                                                                                   |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                                                                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`outline.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)                  |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                     |
| **Object Storage**     | Dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md) `b.s3.alexlebens.dev`) with multi-tier replication |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                               |

## Schedules & Backups

| Job Type          | Schedule        |
| ----------------- | --------------- |
| Postgres Backups  | `0 10 15 * * *` |
| S3 Bucket Backups | `0 3 * * *`     |
| S3 Bucket Backups | `30 2 * * 0`    |
| S3 Bucket Backups | `0 2 * * 0`     |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.10.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/outline)
- **App Sources:**
    - [github.com/outline/outline](https://github.com/outline/outline)
    - [hub.docker.com/r/outlinewiki/outline](https://hub.docker.com/r/outlinewiki/outline)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
