---
title: Streamystats
description: >-
    A statistics service for Jellyfin, providing analytics and data visualization.
icon: material/chart-box-outline
---

<h1 align="center">Streamystats</h1>

<figure markdown="span">
  ![Streamystats](/images/logos/streamystats.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A statistics service for Jellyfin, providing analytics and data visualization.</figcaption>
</figure>

<div align="center">
  <a href="https://streamystats.alexlebens.dev" class="md-button md-button--app">Streamystats</a>
</div>

</br>

## Notes

Streamystats is an analytics and visualization platform for Jellyfin that monitors user activity, stream health, and library playback trends without requiring legacy reporting plugins.

It connects to [Jellyfin](./jellyfin.md) via its REST API to collect playback activity, watch history, and library statistics.

### Key Features

- **Interactive Analytics Dashboard:** Visualizes viewing habits, top-played movies and shows, and watch time trends across devices.
- **AI Recommendations via VectorChord:** Leverages PostgreSQL pgvector embeddings (`VectorChord`) to generate tailored watch recommendations based on historical viewing behavior.
- **Multi-User & Device Breakdown:** Detailed session metrics tracking active transcodes, bitrates, audio codecs, and client devices.
- **PostgreSQL Vector Storage:** High-performance database cluster storing structured stats and embeddings with automated daily backups.

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `65m` CPU / `1.1Gi` Memory                                    |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (local-storage)                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`streamystats.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor                                |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 50 7 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.23.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/streamystats)
- **App Sources:**
    - [github.com/fredrikburmester/streamystats](https://github.com/fredrikburmester/streamystats)
    - [github.com/tensorchord/VectorChord](https://github.com/tensorchord/VectorChord)
    - [github.com/fredrikburmester/streamystats/pkgs/container/streamystats-nextjs](https://github.com/fredrikburmester/streamystats/pkgs/container/streamystats-nextjs)
    - [github.com/fredrikburmester/streamystats/pkgs/container/streamystats-job-server](https://github.com/fredrikburmester/streamystats/pkgs/container/streamystats-job-server)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
