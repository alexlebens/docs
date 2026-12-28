---
title: Lychee
description: >-
    Self-hosted photo management and album gallery platform on cl01tl
icon: material/camera-iris
---

<h1 align="center">Lychee</h1>

<figure markdown="span">
  ![Lychee](/images/logos/lychee.webp){ width="220" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted photo management and album gallery platform on cl01tl.</figcaption>
</figure>

<div align="center">
  <a href="https://pictures.alexlebens.dev" class="md-button md-button--app">Pictures</a>
</div>

</br>

## Notes

[Lychee](https://github.com/LycheeOrg/Lychee) is an open-source, self-hosted photo management and album gallery platform deployed on `cl01tl` using FrankenPHP/Octane (`ghcr.io/lycheeorg/lychee`), backed by CloudNativePG PostgreSQL (`postgres-18-cluster`), Valkey, [Pocket ID](./pocket-id-operator.md) OIDC authentication, a `ceph-block` PVC, and read-only Synology NFS shares.

### Key Features

- **Web & Worker Architecture:** Runs the FrankenPHP Octane web server (`main`, port `8000`) alongside a dedicated Laravel queue worker (`worker`, running 2 concurrent worker processes capped at `1000m` CPU to drain `high,default,low` queues via Valkey) under `www-data` (`33:33`) and `readOnlyRootFilesystem: true`.
- **PostgreSQL & Valkey Persistence:** Stores album and photo metadata in a standalone CloudNativePG PostgreSQL 18 cluster (`DB_CONNECTION=pgsql`) with scheduled backups, routes cache/sessions/queues through a dedicated `valkey` instance, and persists `APP_KEY`, logs, and symlinked upload metadata on a `100Gi` `ceph-block` PVC.
- **Native Pocket ID OIDC:** Configured declaratively via `POCKETID_*` environment variables (`POCKETID_BASE_URL`, `POCKETID_CLIENT_ID`, `POCKETID_CLIENT_SECRET`, `POCKETID_USE_PKCE=true`) paired with `pocket-id-client` (`https://pictures.alexlebens.dev/auth/pocketid/redirect`).
- **SMTP Mail Relay:** Sends account and notification emails through the cluster internal Postfix relay (`postfix.postfix.svc.cluster.local:587`).

### Storage & Automation Architecture

- **PVC Storage:** Generated thumbnails, size variants, and web-clipped uploads are stored on the `100Gi` `ceph-block` PVC (`/app/public/uploads`) without VolSync replication, as derivatives are recreatable from the Synology NFS shares while album/photo metadata is backed up in PostgreSQL.
- **Read-Only Synology NFS Symlink Sync:** Mounts `/volume1/Storage/Pictures/Artists`, `/volume1/Storage/Pictures/Museums`, and `/volume1/Share/Pictures` read-only at `/mnt/Artists`, `/mnt/Museums`, and `/mnt/Pictures` so `php artisan lychee:sync ... --import_via_symlink=1` imports each subfolder (excluding `@eaDir`) as a top-level Lychee album and serves originals directly from NFS without copying them. A `sync` sidecar runs on a configurable schedule (`SYNC_DAY=daily`, `SYNC_TIME=04:00` `America/Chicago`) to import new folders and files across `/mnt/Artists/*`, `/mnt/Museums/*`, and `/mnt/Pictures/*`. Before each run, it checks the Valkey queue (`high`, `default`, `low`) and skips syncing if jobs are still pending, preventing duplicate re-enqueueing.
- **Web Capture Automation (`send-to-webhook` + `n8n`):** Browser right-click image captures are routed through [n8n](./n8n.md) to Lychee's `POST /api/v2/Photo::fromUrl` API endpoint.

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `121m` CPU / `527Mi` Memory                                                          |
| **Storage Requested**  | 116Gi Total &mdash; `100Gi` (ceph-block), `13Gi` (local-storage), `3Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`pictures.alexlebens.dev`)                            |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                             |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                       |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 55 5 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [Web Image Capture with Send to Webhook & n8n](../../Guides/Lychee/send-to-webhook-n8n.md)

## Sources

- **Version:** `v8.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/lychee)
- **App Sources:**
    - [github.com/LycheeOrg/Lychee](https://github.com/LycheeOrg/Lychee)
    - [github.com/LycheeOrg/Lychee/pkgs/container/lychee](https://github.com/LycheeOrg/Lychee/pkgs/container/lychee)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
