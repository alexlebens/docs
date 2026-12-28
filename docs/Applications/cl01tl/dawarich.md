---
title: Dawarich
description: >-
    Self-hosted location tracking and history platform designed to visualize, explore, and manage personal location data.
icon: material/earth
---

<h1 align="center">Dawarich</h1>

<figure markdown="span">
  ![Dawarich](/images/logos/dawarich.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Dawarich](/images/logos/dawarich-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted location tracking and history platform designed to visualize, explore, and manage personal location data.</figcaption>
</figure>

<div align="center">
  <a href="https://dawarich.alexlebens.dev" class="md-button md-button--app">Dawarich</a>
</div>

</br>

## Notes

Dawarich serves as the homelab's self-hosted location history and geospatial tracking platform, acting as a privacy-respecting alternative to Google Timeline (Google Location History). It visualizes visited places, routes, and travel statistics over time.

### Key Features

- **Web Server (`main`)**: Rails application container handling HTTP API endpoints, map rendering, and timeline navigation.
- **Background Worker (`sidekiq`)**: Dedicated Sidekiq container handling asynchronous point ingestion, reverse geocoding lookups, and batch imports from tracking devices.
- **Geospatial Database & Cache**: Backed by a dedicated CloudNativePG PostgreSQL 18 cluster with PostGIS geospatial extensions (`postgis`, `postgis_topology`, `postgis_tiger_geocoder`, `fuzzystrmatch`) and a Valkey instance for Sidekiq queues and Redis caching.

### Location Tracking & Data Ingestion

- **Mobile Tracking**: Ingests continuous background location points from the Dawarich Android tracking app via authenticated HTTP/REST endpoints.
- **Historical Data**: Supports importing historical Google Takeout location history datasets and GPX/GeoJSON exports into the database.
- **Watch Directory**: Persistent directory (`/var/app/tmp/imports/watched`) monitored by the application for automated drop-in batch imports.

### Storage & State Protection

- **Storage (`/var/app/storage`)**: 5Gi `ceph-block` PVC storing uploaded exports, points, and attachments.
- **Public Assets (`/var/app/public`)**: 5Gi `ceph-block` PVC hosting generated static files and cached assets.
- **Watched Imports (`/var/app/tmp/imports/watched`)**: 1Gi `ceph-block` PVC for watched filesystem imports.
- **VolSync Protection**: All three persistent volumes are replicated via VolSync across local Tier A (daily snapshot), Tier C (weekly NAS), and Tier D (weekly Backblaze B2).

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `91m` CPU / `1.4Gi` Memory                                     |
| **Storage Requested**  | 24Gi Total &mdash; `11Gi` (ceph-block), `13Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`dawarich.alexlebens.dev`)      |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                       |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 10 5 * * *` |
| VolSync Backups  | `10 8 * * *`   |
| VolSync Backups  | `15 8 * * *`   |
| VolSync Backups  | `20 8 * * *`   |
| VolSync Backups  | `35 10 * * 1`  |
| VolSync Backups  | `35 10 * * 2`  |
| VolSync Backups  | `35 10 * * 3`  |
| VolSync Backups  | `35 9 * * 1`   |
| VolSync Backups  | `35 9 * * 2`   |
| VolSync Backups  | `35 9 * * 3`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.26.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/dawarich)
- **App Sources:**
    - [github.com/Freika/dawarich](https://github.com/Freika/dawarich)
    - [hub.docker.com/r/freikin/dawarich](https://hub.docker.com/r/freikin/dawarich)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
