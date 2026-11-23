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

Grimmory (formerly Booklore) is a self-hosted book collection and library management application designed to organize, index, and deliver ebooks and reading materials. Features native email integration to dispatch books directly to Kindle devices.

### Key Features

- **Collection & Reading Management:** Catalogs ebooks with comprehensive metadata editing, cover management, and direct email-to-device delivery (e.g. Kindle).
- **Import & Ingestion Storage:** Utilizes dedicated NFS storage claims for automated library folder ingestion (`/bookdrop/ingest`) and book storage (`/data`), complemented by local emptyDir scratch directories for temporary processing.
- **Dedicated MariaDB Cluster:** Backed by an in-cluster MariaDB database managed via the MariaDB Operator, complete with physical S3 backups replicated across Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Configuration & Metadata Protection:** Application state and cache mounted on Ceph block storage (`grimmory-config`) with scheduled VolSync backups replicated across multiple tiers.
- **Authentication:** Integrated with Pocket ID for single sign-on authentication via native OpenID Connect (OIDC).
- **Observability & Health:** Monitored by synthetic Blackbox availability probes (`common-helpers`) internally (`http://grimmory.grimmory:80`) and externally (`https://grimmory.alexlebens.dev`), with Homepage service tiles.

## Deployed Resources

| Component              | Details                                                                       |
| ---------------------- | ----------------------------------------------------------------------------- |
| **Compute (Requests)** | `15m` CPU / `710Mi` Memory                                                    |
| **Storage Requested**  | 12Gi Total &mdash; `5Gi` (ceph-block), `5Gi` (local-path), `2Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`grimmory.alexlebens.dev`)                     |
| **Database / Cache**   | MariaDB                                                                       |
| **Authentication**     | Pocket ID (OIDC SSO)                                                          |
| **Observability**      | Blackbox Probe                                                                |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `40 10 * * 0` |
| VolSync Backups | `40 8 * * *`  |
| VolSync Backups | `40 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grimmory)
- **App Sources:**
    - [github.com/grimmory-tools/grimmory](https://github.com/grimmory-tools/grimmory)
    - [github.com/grimmory-tools/grimmory/pkgs/container/grimmory](https://github.com/grimmory-tools/grimmory/pkgs/container/grimmory)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
