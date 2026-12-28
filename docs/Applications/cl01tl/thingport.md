---
title: Thingport
description: >-
    Open-source 3D model library and manager for 3D printing enthusiasts.
icon: material/cube-outline
---

<h1 align="center">Thingport</h1>

<figure markdown="span">
  ![Thingport](/images/logos/thingport.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Thingport](/images/logos/thingport-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open-source 3D model library and manager for 3D printing enthusiasts.</figcaption>
</figure>

<div align="center">
  <a href="https://thingport.alexlebens.dev" class="md-button md-button--app">Thingport</a>
</div>

</br>

## Notes

Thingport is a self-hosted personal 3D model library designed to organize, search, preview, and download 3D printable files (STL, 3MF, OBJ, etc.) across personal collections and external repositories.

### Key Features

- **3D Model Management:** Centralized indexing and 3D mesh previewing for STL, 3MF, and other slicing assets.
- **Automated Metadata & Solvers:** Integrated with FlareSolverr to bypass anti-bot challenges and fetch details from external model platforms.
- **Multi-Container Architecture:** Deployed with separate frontend (Nginx reverse proxy), backend API (Node.js/Express with Prisma ORM), and FlareSolverr service controllers.
- **Authentication:** Pocket ID (OIDC SSO) integration for centralized authentication.
- **Database & Storage:** Backed by CloudNativePG PostgreSQL 18 with automated S3 object store backups, paired with a 20Gi Ceph-block PVC backed up via VolSync.
- **Security & Hardening:** Runs backend containers as non-root (UID/GID `1000`), drops `ALL` capabilities, and enforces `RuntimeDefault` seccomp profiles.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `35m` CPU / `283Mi` Memory                                     |
| **Storage Requested**  | 32Gi Total &mdash; `20Gi` (ceph-block), `12Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`thingport.alexlebens.dev`)     |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                     |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 55 7 * * *` |
| VolSync Backups  | `10 10 * * 2`  |
| VolSync Backups  | `10 11 * * 2`  |
| VolSync Backups  | `20 12 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.10.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/thingport)
- **App Sources:**
    - [github.com/TautvydasDerzinskas/Thingport](https://github.com/TautvydasDerzinskas/Thingport)
    - [github.com/TautvydasDerzinskas/Thingport/pkgs/container/thingport-backend](https://github.com/TautvydasDerzinskas/Thingport/pkgs/container/thingport-backend)
    - [github.com/TautvydasDerzinskas/Thingport/pkgs/container/thingport-frontend](https://github.com/TautvydasDerzinskas/Thingport/pkgs/container/thingport-frontend)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
