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

Self-hosted resume builder used to create, manage, and export tailored resumes.

Integrates with [PostgreSQL](./cloudnative-pg.md) for data storage, [Valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey) for caching, and [Garage](./garage-b.md) S3 for storing rendered PDF exports and uploads.

I want to explore options about automating some of this. Right now I keep data in my blog for career, but I would like a single source of truth for some of this.

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `61m` CPU / `285Mi` Memory                                                                                   |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                                                                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`resume.alexlebens.dev`)                                                      |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                     |
| **Object Storage**     | Dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md) `b.s3.alexlebens.dev`) with multi-tier replication |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                               |

## Schedules & Backups

| Job Type                  | Schedule      |
| ------------------------- | ------------- |
| Reactive-resume Tasks     | `0 5 7 * * *` |
| S3 Bucket Backups         | `50 3 * * *`  |
| S3 Bucket Backups         | `40 2 * * 0`  |
| S3 Backups (Backblaze B2) | `10 2 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v6.0.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/reactive-resume)
- **App Sources:**
    - [github.com/reactive-resume/reactive-resume](https://github.com/reactive-resume/reactive-resume)
    - [hub.docker.com/r/amruthpillai/reactive-resume](https://hub.docker.com/r/amruthpillai/reactive-resume)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
