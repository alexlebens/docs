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

Designed to scan in and run OCR on files, integrate AI, as well as upload digital documents or by hooking into email.

Based around tagging instead of folders.

Has a decent community, but the UI feels a bit older.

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

| Job Type            | Schedule       |
| ------------------- | -------------- |
| Paperless-ngx Tasks | `0 30 6 * * *` |
| VolSync Backups     | `10 10 * * *`  |
| VolSync Backups     | `15 10 * * *`  |
| VolSync Backups     | `20 10 * * *`  |
| VolSync Backups     | `25 10 * * *`  |
| VolSync Backups     | `50 10 * * 4`  |
| VolSync Backups     | `50 10 * * 5`  |
| VolSync Backups     | `50 10 * * 6`  |
| VolSync Backups     | `50 9 * * 4`   |
| VolSync Backups     | `50 9 * * 5`   |
| VolSync Backups     | `50 9 * * 6`   |
| VolSync Backups     | `55 10 * * 0`  |
| VolSync Backups     | `55 9 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.3.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/paperless-ngx)
- **App Sources:**
    - [github.com/paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
    - [github.com/gotenberg/gotenberg](https://github.com/gotenberg/gotenberg)
    - [github.com/tensorchord/VectorChord](https://github.com/tensorchord/VectorChord)
    - [github.com/paperless-ngx/paperless-ngx/pkgs/container/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx/pkgs/container/paperless-ngx)
    - [hub.docker.com/r/gotenberg/gotenberg](https://hub.docker.com/r/gotenberg/gotenberg)
    - [hub.docker.com/r/apache/tika](https://hub.docker.com/r/apache/tika)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
