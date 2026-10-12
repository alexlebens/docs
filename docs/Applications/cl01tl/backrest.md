---
title: Backrest
description: >-
    Backrest is a web-accessible backup solution built on top of restic.
icon: material/cloud-upload
---

<h1 align="center">Backrest</h1>

<figure markdown="span">
  ![Backrest](/images/logos/backrest.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Backrest](/images/logos/backrest-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A web-accessible backup solution built on top of restic.</figcaption>
</figure>

<div align="center">
  <a href="https://backrest.alexlebens.dev" class="md-button md-button--app">Backrest</a>
</div>

</br>

## Notes

Backrest provides a centralized, web-accessible backup orchestrator and management UI built on top of [restic](https://restic.net/). It automates repository maintenance, scheduled backup runs, snapshot retention/pruning, and restic integrity checks across the homelab.

The backup plans are configured primarily for protecting irreplaceable files, personal documents, and core application state. To conserve storage and bandwidth, heavy video and media collections are intentionally excluded from Backrest backup plans.

### Key Architecture & Workloads

- **Restic Orchestration**: Manages repositories and backup plans with automated cron execution, retention policies (forget and prune), and integrity checks without relying on ad-hoc host cron scripts.
- **Backup Targets & Destinations**: Configured for multi-destination redundancy, targeting remote offsite storage (the offsite PiBox) and cloud storage via Backblaze B2 S3-compatible buckets.
- **Source Mounts**: Homelab datasets are mounted from NFS in **read-only** mode at `/mnt/storage` and `/mnt/share` so that the backup orchestrator cannot inadvertently mutate source files.
- **Authentication & Security**: Protected by an `oauth2-proxy` sidecar integrated with [Pocket ID](./pocket-id-operator/) (OIDC SSO), restricted exclusively to members of the `platform-admin` group.
- **Multi-Tier State Protection**: Both the internal database/state (`/data`, 10Gi `ceph-block`) and configuration (`/config`, 1Gi `ceph-block`) PVCs are backed up via [VolSync](./volsync.md) replicating across Tier A (daily local), Tier C (weekly NAS), and Tier D (weekly Backblaze B2).
- **Observability & Metrics**: Exposes native Prometheus metrics on port 9898 and OAuth2 Proxy metrics on port 44180, scraped by Prometheus via a `ServiceMonitor` and visualized in a custom Grafana dashboard tracking data processed, added volume, file warnings, and operational health.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `40Mi` Memory                                   |
| **Storage Requested**  | 13Gi Total &mdash; `11Gi` (ceph-block), `2Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`backrest.alexlebens.dev`)  |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, Grafana Dashboard, ServiceMonitor          |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 10 * * 4` |
| VolSync Backups | `30 10 * * 5` |
| VolSync Backups | `30 9 * * 4`  |
| VolSync Backups | `30 9 * * 5`  |
| VolSync Backups | `50 7 * * *`  |
| VolSync Backups | `55 7 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.14.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/backrest)
- **App Sources:**
    - [github.com/garethgeorge/backrest](https://github.com/garethgeorge/backrest)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/garethgeorge/backrest/pkgs/container/backrest](https://github.com/garethgeorge/backrest/pkgs/container/backrest)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
