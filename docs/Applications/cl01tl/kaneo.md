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

## Notes

Hooks into Gitea to merge issue tracking in both apps.

Presents as a Kanban board and while a little more limited than Capacities, this seems better for homelab tracking.

Project assets and board attachments are stored on dedicated in-cluster Tier B Garage S3 (`kaneo-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `31m` CPU / `229Mi` Memory                             |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`kaneo.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache               |
| **Authentication**     | Pocket ID (OIDC SSO)                                   |
| **Observability**      | ServiceMonitor                                         |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Kaneo Tasks               | `0 40 5 * * *` |
| S3 Backups (Backblaze B2) | `0 2 * * 4`    |
| S3 Backups (Raspberry Pi) | `30 2 * * 4`   |
| S3 Backups (Synology NAS) | `15 3 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.46.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kaneo)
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
