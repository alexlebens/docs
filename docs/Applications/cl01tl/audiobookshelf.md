---
title: Audiobookshelf
description: >-
    Audiobookshelf is a self-hosted audiobook and podcast server.
icon: simple/audiobookshelf
---

<h1 align="center">Audiobookshelf</h1>

<figure markdown="span">
  ![Audiobookshelf](/images/logos/audiobookshelf.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted audiobook, podcast, and book server.</figcaption>
</figure>

<div align="center">
  <a href="https://audiobookshelf.alexlebens.dev" class="md-button md-button--app">Audiobookshelf</a>
</div>

</br>

## Notes

Audiobookshelf serves as the homelab's central platform for listening to audiobooks and maintaining an archive of subscribed podcast feeds. It also serves as a secondary backup library for ebooks, while [Grimmory](./grimmory.md) remains the primary ebook server.

### Key Workloads & Architecture

- **Audiobookshelf Server**: Deployed as the main container (`2.37.1`) managing audio streams, library metadata, and listening progress synchronization across web and mobile clients.
- **Apprise Notification Sidecar**: Runs alongside the main server in a stateless, in-memory mode (`apprise:v1.5.4`) to dispatch library and system alert events to the homelab's `ntfy` service.
- **Libation Audible Sync**: An automated CronJob running [Libation](https://github.com/rmcrackan/Libation) (`14.2.2`) that imports, decrypts, and catalogs purchased Audible audiobooks. Account configuration and tokens are mounted securely via the Kubernetes Secrets Store CSI driver (`secrets-store.csi.k8s.io`).
- **Libation Debug Container**: A companion zero-replica (`replicas: 0`) Ubuntu pod sharing the Libation configuration volume, ready to scale up for interactive CLI debugging or re-authentication if Audible tokens expire.

### Storage & Media Mounts

- **Application State (`/config`)**: 2Gi `ceph-block` PVC hosting the internal SQLite database, user accounts, and listening history.
- **Metadata Cache (`/metadata`)**: 10Gi `ceph-block` PVC storing transcoded audio chunks, author portraits, and book cover caches.
- **Books Share (`/mnt/store/Books`)**: Attached via NFS in **read-only** mode to safeguard the primary book collection against accidental edits.
- **Audiobooks & Podcasts (`/mnt/store/Audiobooks`, `/mnt/store/Podcasts`)**: Read-write NFS shares mapped directly to the NAS for audio ingestion and automated podcast episode downloads.

### Authentication & Observability

- **Single Sign-On**: Protected with native OpenID Connect (OIDC) through Pocket ID for seamless login across desktop and mobile devices.
- **Monitoring**: Scraped by Prometheus via a `ServiceMonitor` on both the Apprise metrics port (`8000`) and the `audiobookshelf-exporter` metrics port (`9860`), with continuous HTTP 2xx Blackbox availability probes.

### Operational Notes

- Mobile apps do not reliably auto-download full podcast episodes in the background; the service functions best as a permanent centralized podcast archive and on-demand streaming backend.

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `12m` CPU / `220Mi` Memory                                      |
| **Storage Requested**  | 15.5Gi Total &mdash; `12.5Gi` (ceph-block), `3Gi` (nfs-client)  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`audiobookshelf.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                            |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard               |

## Schedules & Backups

| Job Type             | Schedule      |
| -------------------- | ------------- |
| Audiobookshelf Tasks | `0 0 1 * *`   |
| VolSync Backups      | `30 10 * * 1` |
| VolSync Backups      | `30 10 * * 2` |
| VolSync Backups      | `30 10 * * 3` |
| VolSync Backups      | `30 9 * * 1`  |
| VolSync Backups      | `30 9 * * 2`  |
| VolSync Backups      | `30 9 * * 3`  |
| VolSync Backups      | `35 7 * * *`  |
| VolSync Backups      | `40 7 * * *`  |
| VolSync Backups      | `45 7 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.37.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/audiobookshelf)
- **App Sources:**
    - [github.com/advplyr/audiobookshelf](https://github.com/advplyr/audiobookshelf)
    - [github.com/caronc/apprise](https://github.com/caronc/apprise)
    - [github.com/operationeth/audiobookshelf-exporter](https://github.com/operationeth/audiobookshelf-exporter)
    - [github.com/rmcrackan/Libation](https://github.com/rmcrackan/Libation)
    - [github.com/advplyr/audiobookshelf/pkgs/container/audiobookshelf](https://github.com/advplyr/audiobookshelf/pkgs/container/audiobookshelf)
    - [github.com/caronc/apprise-api/pkgs/container/apprise](https://github.com/caronc/apprise-api/pkgs/container/apprise)
    - [github.com/operationeth/audiobookshelf-exporter/pkgs/container/audiobookshelf-exporter](https://github.com/operationeth/audiobookshelf-exporter/pkgs/container/audiobookshelf-exporter)
    - [hub.docker.com/r/rmcrackan/libation](https://hub.docker.com/r/rmcrackan/libation)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
