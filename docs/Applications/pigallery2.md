---
title: PiGallery2
description: >-
    A self-hosted photo gallery with directory-based browsing, automatic scanning, MariaDB backend, and OIDC authentication.
icon: material/image-multiple
---

<h1 align="center">PiGallery2</h1>

<figure markdown="span">
  ![PiGallery2](../images/logos/pigallery2.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![PiGallery2](../images/logos/pigallery2-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }  
  <figcaption>A self-hosted photo gallery with directory-based browsing, automatic scanning, and MariaDB backend.</figcaption>
</figure>

<div align="center">
  <a href="https://gallery.alexlebens.dev" class="md-button md-button--app">PiGallery2</a>
</div>

</br>

## Notes

PiGallery2 is a self-hosted photo gallery that reads directly from a directory structure, automatically scanning and indexing photos without any manual import step.

Key features:

- **Automatic Scanning:** The Synology NAS `Storage/Pictures` directory is mounted read-only at `/app/data/images` and scanned automatically on startup and periodically — no manual import needed.
- **Directory-Based Browsing:** Albums are derived directly from folder structure; no curation or import workflow required.
- **GitOps Config via Direct ENV:** All application settings are defined declaratively in `values.yaml` using native `typeconfig` environment variables (e.g. `Database-type`, `MYSQL_*`, `Messaging-Email-*`, `Users-oidc-*`).
- **MariaDB Backend:** Powered by an operator-managed MariaDB cluster (`mariadb-cluster`) with automated physical backups.
- **Email Notifications:** Configured to relay emails through the internal Postfix SMTP relay (`postfix.postfix.svc.cluster.local:587`).
- **OIDC Authentication:** Integrated with Pocket ID for Single Sign-On, with client credentials securely injected from OpenBao secrets at runtime.


## Deployed Resources

| Component              | Details                                                                             |
| ---------------------- | ----------------------------------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `256Mi` Memory                                                          |
| **Storage Requested**  | `5Gi` (ceph-block: MariaDB), `1Gi` NFS (read-only: Pictures)                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`gallery.alexlebens.dev`)                            |
| **Database**           | MariaDB (`pigallery2-mariadb-cluster`)                                             |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                |
| **Email Relay**        | Postfix (`postfix.postfix.svc.cluster.local:587`)                                    |
| **Observability**      | Blackbox Probe                                                                      |

## Schedules & Backups

| Job Type                  | Schedule      |
| ------------------------- | ------------- |
| MariaDB Backup (Local)    | `0 0 * * *`   |
| MariaDB Backup (Remote)   | `0 0 * * 0`   |
| MariaDB Backup (External) | `0 0 * * 6`   |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `3.5.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pigallery2)
- **App Sources:**
    - [github.com/bpatrik/pigallery2](https://github.com/bpatrik/pigallery2)
    - [hub.docker.com/r/bpatrik/pigallery2](https://hub.docker.com/r/bpatrik/pigallery2)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
