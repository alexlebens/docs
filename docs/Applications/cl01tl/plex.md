---
title: Plex
description: >-
    Plex organizes video, music, and photos from personal media libraries and streams them to smart TVs, streaming boxes, and mobile devices.
icon: simple/plex
---

<h1 align="center">Plex</h1>

<figure markdown="span">
  ![Plex](/images/logos/plex.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Organizes video, music, and photos from personal media libraries and streams them to smart TVs, streaming boxes, and mobile devices.</figcaption>
</figure>

<div align="center">
  <a href="https://plex.alexlebens.dev" class="md-button md-button--app">Plex</a>
</div>

</br>

## Notes

Plex is a personal media streaming server deployed on the `cl01tl` cluster that organizes video, music, and photo collections and streams them across clients. While primary day-to-day homelab media playback has migrated to [Jellyfin](./jellyfin.md), Plex is maintained and actively running for seamless remote sharing with family and friends due to its widespread client app ecosystem.

### Key Features

- **Media Streaming & Organization:** Centralizes movies, television, music, and home photos with metadata scrapers and client playback synchronization.
- **Hardware Acceleration:** Configured with an Intel UHD GPU (`gpu.intel.com/i915: 1`) for hardware-accelerated transcoding.
- **Node Anti-Affinity:** Soft anti-affinity configured against `llama-server` to balance compute and GPU load across cluster nodes.
- **Hybrid Storage Layout:** Configuration and database state are stored on high-performance Ceph block storage (`200Gi` PVC), while bulk media libraries are mounted read-only via Synology NFS (`/mnt/store`). Transcodes are directed to an `emptyDir` scratch volume to minimize disk wear.
- **Dual Network Access:** Direct client connections are served via a dedicated Cilium LoadBalancer IP (`10.234.0.33:32400`), while web access is routed through the Traefik Gateway HTTPRoute (`plex.alexlebens.dev`).
- **Authentication:** Native authentication via Plex.tv cloud accounts and client token management.
- **Observability:** Monitored using Blackbox exporter availability probes checking the `/identity` endpoint from both in-cluster probers and external Raspberry Pi probers (`ps08rp`, `ps09rp`).

## Deployed Resources

| Component              | Details                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `1000Mi` Memory                                                              |
| **GPU / Acceleration** | `gpu.intel.com/i915: 1`                                                                   |
| **Storage Requested**  | 201Gi Total &mdash; `200Gi` (ceph-block), `1Gi` (nfs-client)                              |
| **Connectivity**       | LoadBalancer (`10.234.0.33:32400`), HTTPRoute via traefik-gateway (`plex.alexlebens.dev`) |
| **Authentication**     | Plex.tv Cloud Auth / Native                                                               |
| **Observability**      | Blackbox Probe                                                                            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.43.5.11079-b3b13e506-ls330`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/plex)
- **App Sources:**
    - [www.plex.tv](https://www.plex.tv/)
    - [github.com/linuxserver/docker-plex](https://github.com/linuxserver/docker-plex)
    - [github.com/linuxserver/docker-plex/pkgs/container/plex](https://github.com/linuxserver/docker-plex/pkgs/container/plex)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
