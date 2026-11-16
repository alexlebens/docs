---
title: PicPeak
description: >-
    Self-hosted photo gallery, event sharing, and digital asset platform on cl01tl
icon: material/camera-burst
---

<h1 align="center">PicPeak</h1>

<figure markdown="span">
  ![PicPeak](/images/logos/picpeak.webp){ width="220" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted photo gallery, event sharing, and digital asset platform on cl01tl.</figcaption>
</figure>

<div align="center">
  <a href="https://pictures.alexlebens.dev" class="md-button md-button--app">Pictures</a>
</div>

</br>

## Notes

[PicPeak](https://github.com/PicPeak/picpeak) is an open-source, self-hosted photo gallery and client delivery platform deployed on `cl01tl` using the all-in-one container image (`picpeak/aio`), backed by CloudNativePG PostgreSQL (`postgres-18-cluster`), [Garage Tier B](./garage-b.md) (`b.s3`), [Pocket ID](./pocket-id-operator.md) OIDC authentication, and read-only Synology NFS shares. It replaces PiGallery 2 while supporting both existing NAS photo trees and web-clipped uploads.

### Key Features

- **All-in-One Kubernetes Runtime:** Runs `picpeak/aio` (port `3000`) under strict non-root (`1001:1001`) and `readOnlyRootFilesystem: true` security contexts, avoiding the hardcoded Docker resolver in upstream `picpeak/frontend`.
- **PostgreSQL & VolSync Persistence:** Stores gallery metadata in a standalone CloudNativePG PostgreSQL 18 cluster (`DATABASE_CLIENT=pg`) and application state (`5Gi` `ceph-block` PVC mounted at `/data` and subpath `db` at `/app/data`) replicated across Tiers A, C, and D via VolSync.
- **Internal S3 Endpoint Preload (`/app/picpeak-init.js`):** Preloaded via `NODE_OPTIONS=--require /app/picpeak-init.js` to wrap `s3EndpointPolicy` so the configured internal cluster S3 endpoint (`STORAGE_S3_ENDPOINT`) is permitted in production mode.
- **Pocket ID Admin SSO:** Provisions a confidential OIDC client and OpenBao-backed secret (`picpeak-oidc-secret`) via `pocket-id-client` for manual configuration in **Settings → Privacy & Security → Single Sign-On (OIDC)**.
- **SMTP Mail Relay:** Dispatches notifications through the cluster internal Postfix relay (`postfix.postfix.svc.cluster.local:25`).

### Storage & Automation Architecture

- **Single S3 Backend & Mixed Storage Model:** PicPeak initializes a single active `StorageBackend` singleton (`STORAGE_BACKEND=s3`), so S3 uploads and cached derivatives cannot be split across two distinct S3 endpoints simultaneously. PicPeak targets **Garage S3 Tier B (`b.s3`)** (`picpeak-assets`) for low-latency in-cluster reads and writes of managed uploads plus all generated thumbnails, lightbox previews, and ZIP download archives, with automated `s3-bucket` replication schedules to Tier A (`ps02sn`), Tier C (`ps10rp`), and Tier D (Backblaze B2).
- **Read-Only Synology NFS Reference Mode:** Three Synology NFS paths (`/volume1/Storage/Pictures/Artists`, `/volume1/Storage/Pictures/Museums`, and `/volume1/Share/Pictures`) are mounted read-only under `EXTERNAL_MEDIA_ROOT=/mnt` (`/mnt/Artists`, `/mnt/Museums`, and `/mnt/Pictures`, anchored on an `emptyDir` at `/mnt`) with polling filesystem watch enabled (`EXTERNAL_MEDIA_WATCH=true`, `EXTERNAL_MEDIA_WATCH_POLLING=true`). In Reference Mode, source images remain untouched on NFS while PicPeak caches generated thumbnails and previews in `b.s3`.
- **Web Capture Automation (`send-to-webhook` + `n8n`):** Browser right-click image captures are routed through [n8n](./n8n.md) (`INTEGRATION_PRIVATE_ORIGINS` includes `http://n8n-main.n8n:5678` and `https://n8n.alexlebens.dev`) and uploaded into managed S3 galleries via PicPeak's REST API.

## Deployed Resources

| Component              | Details                                                                        |
| ---------------------- | ------------------------------------------------------------------------------ |
| **Compute (Requests)** | `65m` CPU / `328Mi` Memory                                                     |
| **Storage Requested**  | 20Gi Total &mdash; `5Gi` (ceph-block), `12Gi` (local-path), `3Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`pictures.alexlebens.dev`)                      |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                     |
| **Authentication**     | Pocket ID (OIDC SSO)                                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                 |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Postgres Backups          | `0 30 6 * * *` |
| S3 Backups (Backblaze B2) | `5 2 * * 5`    |
| S3 Backups (Raspberry Pi) | `35 2 * * 5`   |
| S3 Backups (Synology NAS) | `45 3 * * *`   |
| VolSync Backups           | `25 10 * * *`  |
| VolSync Backups           | `55 10 * * 0`  |
| VolSync Backups           | `55 9 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [Web Image Capture with Send to Webhook & n8n](../../Guides/PicPeak/send-to-webhook-n8n.md)

## Sources

- **Version:** `3.135.15`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/picpeak)
- **App Sources:**
    - [github.com/PicPeak/picpeak](https://github.com/PicPeak/picpeak)
    - [hub.docker.com/r/picpeak/aio](https://hub.docker.com/r/picpeak/aio)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
