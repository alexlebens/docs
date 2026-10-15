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

A little finicky and not as polished as Plex, but it is open source and supports plugins.

Planned migration to PostgreSQL when feature is supported.

Connects to [TubeArchivist](./tubearchivist.md) for YouTube videos, [Yamtrack](./yamtrack.md) for watch history, and [Streamystats](./streamystats.md) for statistics and analytics.

## Deployed Resources

| Component              | Details                                                      |
| ---------------------- | ------------------------------------------------------------ |
| **Compute (Requests)** | `111m` CPU / `2.0Gi` Memory                                  |
| **GPU / Acceleration** | intel/i915: 1                                                |
| **Storage Requested**  | 207Gi Total &mdash; `205Gi` (ceph-block), `2Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`jellyfin.alexlebens.dev`)    |
| **Database / Search**   | Meilisearch                                                  |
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
