---
title: Tdarr
description: >-
    Tdarr - Distributed transcode automation using FFmpeg/HandBrake + Audio/Video library analytics + video health checking.
icon: material/play-network
---

<h1 align="center">Tdarr</h1>

<figure markdown="span">
  ![Tdarr](/images/logos/tdarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Distributed transcode automation using FFmpeg/HandBrake + Audio/Video library analytics + video health checking.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/efoyfu82ddxj4c?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://tdarr.alexlebens.dev" class="md-button md-button--app">Tdarr</a>
</div>

</br>

## Notes

Tdarr is a distributed transcoding automation system and media health checker designed to process audio and video libraries across multiple worker nodes using FFmpeg and HandBrake.

### Key Features

- **Distributed Node Transcoding:** Distributes encoding workloads across cluster nodes utilizing hardware acceleration (Intel QuickSync via `gpu.intel.com/i915`).
- **Media Library Health Checks:** Analyzes video and audio files for corruption, bad frames, or unreadable streams.
- **Authentication & SSO:** Native integration with Pocket ID (OIDC SSO).
- **Observability:** Telemetry scraped by Prometheus via `tdarr-exporter` and visual dashboards in Grafana.
- **Storage & NFS Tuning:** Uses CephFS (`/tcache`) for transcode scratch and mounts `/volume1/Storage` over NFSv4.1 with `rsize=1048576`, `wsize=1048576`, and `noatime` paired with [Synology NFS Block Size Tuning](../../Infrastructure/Configuration/synology-nfs-tuning.md).

## Deployed Resources

| Component              | Details                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `126m` CPU / `940Mi` Memory                                                             |
| **GPU / Acceleration** | intel/i915: 1                                                                           |
| **Storage Requested**  | 201Gi Total &mdash; `100Gi` (ceph-block), `100Gi` (ceph-filesystem), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`tdarr.alexlebens.dev`)                                  |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                       |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `10 10 * * 0` |
| VolSync Backups | `10 10 * * 1` |
| VolSync Backups | `10 11 * * 0` |
| VolSync Backups | `10 11 * * 1` |
| VolSync Backups | `10 12 * * *` |
| VolSync Backups | `15 12 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.14.00`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tdarr)
- **App Sources:**
    - [github.com/HaveAGitGat/Tdarr](https://github.com/HaveAGitGat/Tdarr)
    - [github.com/homeylab/tdarr-exporter](https://github.com/homeylab/tdarr-exporter)
    - [github.com/haveagitgat/Tdarr/pkgs/container/tdarr](https://github.com/haveagitgat/Tdarr/pkgs/container/tdarr)
    - [github.com/users/haveagitgat/packages/container/package/tdarr_node](https://github.com/users/haveagitgat/packages/container/package/tdarr_node)
    - [hub.docker.com/r/homeylab/tdarr-exporter](https://hub.docker.com/r/homeylab/tdarr-exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [github.com/homeylab/helm-charts/tree/main/charts/tdarr-exporter](https://github.com/homeylab/helm-charts/tree/main/charts/tdarr-exporter)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
