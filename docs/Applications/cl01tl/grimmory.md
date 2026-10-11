---
title: Grimmory
description: >-
    Grimmory is a self-hosted application for managing your entire book collection in one place.
icon: material/bookshelf
---

<h1 align="center">Grimmory</h1>

<figure markdown="span">
  ![Grimmory](/images/logos/grimmory.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted application for managing your entire book collection in one place.</figcaption>
</figure>

<div align="center">
  <a href="https://grimmory.alexlebens.dev" class="md-button md-button--app">Grimmory</a>
</div>

</br>

## Notes

Used to be called 'Booklore'. Very good management for books. Can even email to Kindle.

Only app that uses [MariaDB](./mariadb-operator/).

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `450Mi` Memory                                |
| **Storage Requested**  | 7Gi Total &mdash; `5Gi` (ceph-block), `2Gi` (nfs-client)  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`grimmory.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                      |
| **Observability**      | Blackbox Probe                                            |

## Schedules & Backups

| Job Type                        | Target            | Frequency         | Schedule      |
| ------------------------------- | ----------------- | ----------------- | ------------- |
| MariaDB Physical Backup (Local) | `backup-local`    | Daily             | `0 0 * * *`   |
| MariaDB Physical Backup (Remote)| `backup-remote`   | Weekly (Sunday)   | `0 0 * * 0`   |
| MariaDB Physical Backup (Cloud) | `backup-external` | Weekly (Saturday) | `0 0 * * 6`   |
| VolSync Backups (Tier A)        | `grimmory-config` | Daily             | `40 8 * * *`  |
| VolSync Backups (Tier C)        | `grimmory-config` | Weekly (Sunday)   | `40 10 * * 0` |
| VolSync Backups (Tier D)        | `grimmory-config` | Weekly (Sunday)   | `40 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grimmory)
- **App Sources:**
    - [github.com/grimmory-tools/grimmory](https://github.com/grimmory-tools/grimmory)
    - [github.com/grimmory-tools/grimmory/pkgs/container/grimmory](https://github.com/grimmory-tools/grimmory/pkgs/container/grimmory)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
