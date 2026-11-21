---
title: Immich
description: >-
    High performance self-hosted photo and video management solution.
icon: simple/immich
---

<h1 align="center">Immich</h1>

<figure markdown="span">
  ![Immich](/images/logos/immich.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>High performance self-hosted photo and video management solution.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyewmhz2by8b?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://immich.alexlebens.dev" class="md-button md-button--app">Immich</a>
</div>

</br>

## Notes

Immich is a high-performance self-hosted photo and video backup solution providing timeline browsing, facial recognition, search, and mobile synchronization.

Photos are stored internally on high-speed Ceph block storage, though a full copy is also kept on the NAS. Publicly accessible via Cloudflare Tunnel for external sharing links and mobile uploads. The collection is curated from the raw photo archive saved in Google Photos.

### Key Features

- **Photo & Video Timeline:** Fast multi-device backup and timeline synchronization for iOS and Android with automated metadata extraction (EXIF, geolocation).
- **Machine Learning & Hardware Acceleration:** Dedicated machine-learning container utilizing Intel QuickSync iGPU (`intel/i915`) with OpenVINO acceleration for facial recognition, object detection, and smart CLIP vector search.
- **Vector Search Database:** Supported by CloudNative-PG Postgres 18 cluster with TensorChord's `vectorchord` extension for accelerated nearest-neighbor image queries, with scheduled daily S3 backups.
- **Memories & Push Notifications:** Sidecar service (`immich-memories-notify`) scanning photo archives for "on this day" historical highlights and dispatching push alerts to devices via [ntfy](./ntfy.md).
- **Secure Remote Access & SSO:** Native OIDC integration with Pocket ID for SSO, paired with Cloudflare Tunnel (`cloudflared`) for secure public link sharing without exposing edge router ports.
- **Storage & Backup Topology:** 100Gi primary upload storage on Ceph block storage (`ceph-block`) protected by multi-tier VolSync backups replicated to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Observability:** Prometheus ServiceMonitor scraping server metrics API and microservices endpoints, coupled with synthetic Blackbox probes and a dedicated Grafana dashboard.

## Deployed Resources

| Component              | Details                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `66m` CPU / `1.2Gi` Memory                                                                 |
| **GPU / Acceleration** | intel/i915: 1                                                                              |
| **Storage Requested**  | 124Gi Total &mdash; `111Gi` (ceph-block), `13Gi` (local-path)                              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`immich.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                          |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 40 5 * * *` |
| VolSync Backups  | `40 10 * * 3`  |
| VolSync Backups  | `40 9 * * 3`   |
| VolSync Backups  | `55 8 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.4.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/immich)
- **App Sources:**
    - [github.com/immich-app/immich](https://github.com/immich-app/immich)
    - [github.com/ismaildakrory/immich-memories-notify](https://github.com/ismaildakrory/immich-memories-notify)
    - [github.com/immich-app/immich/pkgs/container/immich-server](https://github.com/immich-app/immich/pkgs/container/immich-server)
    - [github.com/orgs/immich-app/packages/container/package/immich-machine-learning](https://github.com/orgs/immich-app/packages/container/package/immich-machine-learning)
    - [github.com/ismaildakrory/immich-memories-notify/pkgs/container/immich-memories-notify](https://github.com/ismaildakrory/immich-memories-notify/pkgs/container/immich-memories-notify)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
