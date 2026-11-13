---
title: Reactive Resume
description: >-
    A free and open-source resume builder that simplifies the process of creating, updating, and sharing your resume.
icon: material/file-account
---

<h1 align="center">Reactive Resume</h1>

<figure markdown="span">
  ![Reactive Resume](/images/logos/reactive-resume.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Reactive Resume](/images/logos/reactive-resume-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A free and open-source resume builder that simplifies the process of creating, updating, and sharing your resume.</figcaption>
</figure>

<div align="center">
  <a href="https://resume.alexlebens.dev" class="md-button md-button--app">Resume</a>
</div>

</br>

## Notes

Reactive Resume is a self-hosted, privacy-respecting resume builder designed to simplify creating, versioning, and exporting modern resumes in PDF format.

The platform stores application documents and metadata within a dedicated [CloudNativePG](./cloudnative-pg.md) PostgreSQL database, uses [Valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey) for session and high-speed data caching, and persists rendered PDF exports and profile assets directly to [Garage](./garage-b.md) S3 object storage.

### Key Features

- **Dynamic Resume Creation:** Provides modular section templates, custom styling, multi-language support, and atomic versioning.
- **Microservices & Database Tier:** High-performance database operations powered by CloudNativePG with continuous WAL archiving and daily S3 snapshots.
- **S3 Object Storage Integration:** Uploaded profile photos, user assets, and generated PDF exports stored in dedicated Garage S3 buckets.
- **Authentication & SSO:** Protected via native OpenID Connect (OIDC) single sign-on through Pocket ID.
- **Tiered Backups:** Comprehensive backup coverage across PostgreSQL database tiers and tiered S3 object backups across local NAS (Tier A), off-site Pi (Tier C), and Backblaze B2 (Tier D).
- **Observability:** Synthetic Blackbox probes monitor health and route availability across cluster and satellite probe runners.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `51m` CPU / `515Mi` Memory                                 |
| **Storage Requested**  | 13Gi Total &mdash; `1Gi` (ceph-block), `12Gi` (local-path) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`resume.alexlebens.dev`)    |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type                  | Schedule      |
| ------------------------- | ------------- |
| Postgres Backups          | `0 0 7 * * *` |
| S3 Backups (Backblaze B2) | `10 2 * * 0`  |
| S3 Bucket Backups         | `40 2 * * 0`  |
| S3 Bucket Backups         | `50 3 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v6.1.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/reactive-resume)
- **App Sources:**
    - [github.com/reactive-resume/reactive-resume](https://github.com/reactive-resume/reactive-resume)
    - [hub.docker.com/r/amruthpillai/reactive-resume](https://hub.docker.com/r/amruthpillai/reactive-resume)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
