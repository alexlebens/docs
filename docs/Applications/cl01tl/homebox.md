---
title: Homebox
description: >-
    Open-source home inventory and asset management system.
icon: material/archive-outline
---

<h1 align="center">Homebox</h1>

<figure markdown="span">
  ![Homebox](/images/logos/homebox.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open-source home inventory and asset management application for organizing physical items, locations, and warranties.</figcaption>
</figure>

<div align="center">
  <a href="https://homebox.alexlebens.dev" class="md-button md-button--app">Homebox</a>
</div>

</br>

## Notes

Homebox is an open-source home inventory and asset management system designed for tracking physical belongings, warranty information, locations, and item specifications across household spaces.

### Key Features

- **Item & Asset Tracking:** Manage items, serial numbers, purchase dates, warranty expirations, and custom fields with QR and barcode generation.
- **Hierarchical Locations:** Organize storage locations into intuitive parent-child relationships (e.g., Room > Closet > Shelf > Bin).
- **Multi-Tier S3 Storage:** Attachments, manuals, and receipts are stored on in-cluster Tier B Garage S3 (`homebox-assets` on [`garage-b`](garage-b.md)) with automated daily cross-tier replication to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D offsite (Backblaze B2).
- **Dedicated Database:** CloudNative-PG Postgres 18 cluster with scheduled daily backups to S3 object storage.
- **Email Notifications:** Built-in mailer integration with in-cluster Postfix SMTP relay (`postfix.postfix.svc.cluster.local:587`).
- **Authentication & SSO:** Native OpenID Connect (OIDC) Single Sign-On via Pocket ID with automated client registration and local authentication disabled.
- **Security & Hardening:** Enforces `seccompProfile: { type: RuntimeDefault }`, non-root execution (`runAsNonRoot: true`, UID/GID `65532`), dropped Linux capabilities (`drop: [ALL]`), and a read-only root filesystem (`readOnlyRootFilesystem: true`).
- **Observability:** Synthetic HTTP probes monitored by Prometheus Blackbox exporter (`common-helpers`) both internally (`http://homebox.homebox:80`) and externally (`https://homebox.alexlebens.dev`), with Homepage integration on `HTTPRoute`.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `30m` CPU / `286Mi` Memory                               |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (local-path)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`homebox.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                               |
| **Authentication**     | Pocket ID (OIDC SSO)                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor                           |

## Schedules & Backups

| Job Type          | Schedule       |
| ----------------- | -------------- |
| Postgres Backups  | `0 30 5 * * *` |
| S3 Bucket Backups | `0 2 * * 3`    |
| S3 Bucket Backups | `10 3 * * *`   |
| S3 Bucket Backups | `30 2 * * 3`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.27.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/homebox)
- **App Sources:**
    - [homebox.software](https://homebox.software)
    - [github.com/sysadminsmedia/homebox](https://github.com/sysadminsmedia/homebox)
    - [hub.docker.com/r/sysadminsmedia/homebox](https://hub.docker.com/r/sysadminsmedia/homebox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
