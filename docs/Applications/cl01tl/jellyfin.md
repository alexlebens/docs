---
title: Jellyfin
description: >-
    Jellyfin is a Free Software Media System that puts you in control of managing and streaming your media.
icon: simple/jellyfin
---

<h1 align="center">Jellyfin</h1>

<figure markdown="span">
  ![Jellyfin](/images/logos/jellyfin.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Free Software Media System that puts you in control of managing and streaming your media.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyexf5b53i8f?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://jellyfin.alexlebens.dev" class="md-button md-button--app">Jellyfin</a>
</div>

</br>

## Notes

Jellyfin is a self-hosted media streaming server providing centralized control, organization, and streaming of movies, TV shows, and web video libraries. While slightly more finicky and less polished than Plex, it is fully open-source and features a rich ecosystem of community plugins.

Planned migration to PostgreSQL when native support is upstreamed.

### Key Features

- **Media Streaming & Organization:** Centralizes movies, television shows, and YouTube web video libraries with customizable metadata scrapers and artwork fetchers.
- **Hardware Acceleration:** Utilizes an Intel UHD GPU (`intel/i915`) for hardware-accelerated transcoding, with active pod anti-affinity to avoid co-locating with [Plex](./plex.md).
- **In-Memory Transcoding:** Employs an 8Gi in-memory `emptyDir` scratch volume (`/cache/transcodes`) for high-throughput, low-latency video transcode segments while sparing NVMe disk write wear.
- **Enhanced Search:** Integrated with Meilisearch backend running on dedicated Ceph block storage to provide lightning-fast full-text media search and typo tolerance.
- **Ecosystem Integrations:** Connects with [TubeArchivist](./tubearchivist.md) for YouTube media imports, [Yamtrack](./yamtrack.md) for automated watch history tracking, and [Streamystats](./streamystats.md) for detailed streaming analytics.
- **Authentication:** Native authentication with built-in user accounts and granular profile permissions.
- **Observability:** Monitored via Prometheus ServiceMonitor scraping the `jellyfin-exporter` sidecar (`:9594`), internal and external Blackbox availability probes, and a dedicated Grafana dashboard.
- **Data Protection:** Multi-tier backups managed by VolSync replicating configuration snapshots to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).

## Deployed Resources

| Component              | Details                                                      |
| ---------------------- | ------------------------------------------------------------ |
| **Compute (Requests)** | `111m` CPU / `2.0Gi` Memory                                  |
| **GPU / Acceleration** | intel/i915: 1                                                |
| **Storage Requested**  | 207Gi Total &mdash; `205Gi` (ceph-block), `2Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`jellyfin.alexlebens.dev`)    |
| **Database / Search**  | Meilisearch                                                  |
| **Authentication**     | Native Authentication                                        |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard            |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `0 9 * * *`   |
| VolSync Backups | `40 10 * * 4` |
| VolSync Backups | `40 9 * * 4`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `12.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/jellyfin)
- **App Sources:**
    - [github.com/jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)
    - [github.com/jellyfin/jellyfin/pkgs/container/jellyfin](https://github.com/jellyfin/jellyfin/pkgs/container/jellyfin)
    - [github.com/rebelcore/jellyfin_exporter](https://github.com/rebelcore/jellyfin_exporter)
    - [hub.docker.com/r/rebelcore/jellyfin-exporter](https://hub.docker.com/r/rebelcore/jellyfin-exporter)
    - [github.com/jellyfin/jellyfin-helm/tree/master/charts/jellyfin](https://github.com/jellyfin/jellyfin-helm/tree/master/charts/jellyfin)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
