---
title: Navidrome
description: >-
    Navidrome is an open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.
icon: material/music-box
---

<h1 align="center">Navidrome</h1>

<figure markdown="span">
  ![Navidrome](/images/logos/navidrome.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/F32fd2rfb?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://feishin.alexlebens.dev" class="md-button md-button--app">Feishin</a>
  <a href="https://navidrome.alexlebens.dev" class="md-button md-button--app">Navidrome</a>
</div>

</br>

## Notes

Navidrome is a lightweight, modern music server and streamer compatible with Subsonic/Madsonic API clients.

### Key Features

- **Subsonic API:** Wide ecosystem compatibility with clients including Feishin, Symfonium, Tempus, DSub, and Substreamer.
- **AudioMuse Integration:** Leverages the [AudioMuse](https://github.com/NeptuneHub/AudioMuse-AI-NV-plugin) plugin for sonic analysis and AI-assisted Instant Mix / Radio generation.
- **Feishin Web Client:** Deployed as an integrated web frontend companion to the Subsonic backend.
- **Dedicated Media Streaming:** Segregated music collection serving independent of Jellyfin.

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `71m` CPU / `1019Mi` Memory                                                        |
| **GPU / Acceleration** | intel/i915: 1                                                                      |
| **Storage Requested**  | 14Gi Total &mdash; `11Gi` (ceph-block), `3Gi` (nfs-client)                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`feishin.alexlebens.dev, navidrome.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                  |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 10 6 * * *` |
| VolSync Backups  | `5 10 * * *`   |
| VolSync Backups  | `50 10 * * 3`  |
| VolSync Backups  | `50 9 * * 3`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.64.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/navidrome)
- **App Sources:**
    - [github.com/navidrome/navidrome](https://github.com/navidrome/navidrome)
    - [github.com/jeffvli/feishin](https://github.com/jeffvli/feishin)
    - [github.com/NeptuneHub/AudioMuse-AI](https://github.com/NeptuneHub/AudioMuse-AI)
    - [github.com/NeptuneHub/AudioMuse-AI-NV-plugin](https://github.com/NeptuneHub/AudioMuse-AI-NV-plugin)
    - [github.com/J0R6IT0/navidrome-lyrics-plugin](https://github.com/J0R6IT0/navidrome-lyrics-plugin)
    - [github.com/andykelk/navidrome-ntfy-plugin](https://github.com/andykelk/navidrome-ntfy-plugin)
    - [github.com/navidrome/navidrome/pkgs/container/navidrome](https://github.com/navidrome/navidrome/pkgs/container/navidrome)
    - [github.com/jeffvli/feishin/pkgs/container/feishin](https://github.com/jeffvli/feishin/pkgs/container/feishin)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
