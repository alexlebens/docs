---
title: Kaneo
description: >-
    All you need. Nothing you don't. Open source project management that works for you, not against you.
icon: material/application
---

<h1 align="center">Kaneo</h1>

<figure markdown="span">
  ![Kaneo](/images/logos/kaneo.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>All you need. Nothing you don't. Open source project management that works for you, not against you.</figcaption>
</figure>

<div align="center">
  <a href="https://kaneo.alexlebens.dev" class="md-button md-button--app">Kaneo</a>
</div>

</br>

!!! warning "Deprecated: superseded by GitLab"

    Kaneo has been superseded by [GitLab](gitlab.md) Work Items and boards. Its workloads (`kaneo`, `valkey`) are scaled down to 0, scheduled Postgres backups are suspended, `kaneo-postgres-cluster` is hibernated (`cnpg.io/hibernation: "on"`), and its Homepage tile is disabled. PVCs, the `kaneo-assets` Garage S3 bucket, and backups are retained temporarily for rollback. The sections below describe the legacy configuration.

## Notes

Kaneo is an open-source project management and issue tracking solution designed as a modern Kanban board for homelab task and project tracking.

### Key Features

- **Kanban Board:** Interactive project management with columns, tasks, priorities, and workflow organization.
- **GitLab Cross-Referencing:** Kaneo tasks reference [GitLab](gitlab.md) work items and merge requests by identifier; Kaneo is being phased out in favor of GitLab work items and boards.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) with automatic user authentication.
- **Dedicated Database & Caching:** CloudNativePG PostgreSQL 18 cluster with Valkey cache backend.
- **Multi-Tier S3 Object Storage:** Project assets and board attachments are stored on dedicated in-cluster Tier B Garage S3 (`kaneo-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Security & Hardening:** Runs as non-root (`runAsNonRoot: true`, UID/GID `1001`), drops `ALL` capabilities, and enforces `seccompProfile: { type: RuntimeDefault }`.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `56m` CPU / `407Mi` Memory                             |
| **Storage Requested**  | 13Gi Total &mdash; `13Gi` (local-storage)              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`kaneo.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache               |
| **Authentication**     | Pocket ID (OIDC SSO)                                   |
| **Observability**      | Blackbox Probe, ServiceMonitor                         |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Postgres Backups          | `0 45 5 * * *` |
| S3 Backups (Backblaze B2) | `0 2 * * 4`    |
| S3 Backups (Raspberry Pi) | `30 2 * * 4`   |
| S3 Backups (Synology NAS) | `15 3 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.53.0`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/kaneo)
- **App Sources:**
    - [kaneo.app](https://kaneo.app)
    - [github.com/usekaneo/kaneo](https://github.com/usekaneo/kaneo)
    - [github.com/usekaneo/kaneo/pkgs/container/kaneo](https://github.com/usekaneo/kaneo/pkgs/container/kaneo)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
