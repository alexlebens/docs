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

Navidrome is an open-source, lightweight web-based music server and audio streamer deployed on the `cl01tl` cluster. Compatible with the Subsonic/Madsonic API ecosystem, it serves personal digital music collections across mobile and desktop clients while preserving local control over music libraries.

### Key Features

- **Subsonic API Compatibility:** Provides broad compatibility with Subsonic clients including Feishin, Symfonium, Tempus, DSub, and Substreamer.
- **Feishin Web Companion:** Deployed alongside an integrated Feishin web frontend client routed through Traefik Gateway (`feishin.alexlebens.dev`).
- **AI-Assisted Audio Analysis:** Integrates the AudioMuse AI backend and custom Navidrome C++ plugin for deep audio analysis, music embeddings, and dynamic Instant Mix / Radio generation.
- **Dynamic Plugin Subsystem:** Automatically downloads and mounts runtime plugins on startup, including AudioMuse AI, lyrics scraping (`nd-lyrics`), and Ntfy notifications for playback events.
- **Hybrid Storage & Transcoding:** Mounts primary music libraries and automated downloader folders read-only directly from Synology NFS (`/volume1/Storage/Music`), storing database metadata on Ceph block storage with an Intel GPU passed through (`gpu.intel.com/i915: 1`) for hardware-accelerated transcoding.
- **Observability:** Monitored via Blackbox probes and ServiceMonitor Prometheus metrics scraping, paired with a dedicated [Grafana Dashboard](https://grafana.alexlebens.dev/goto/F32fd2rfb?orgId=1).

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `95m` CPU / `1.2Gi` Memory                                                         |
| **GPU / Acceleration** | intel/i915: 1                                                                      |
| **Storage Requested**  | 26Gi Total &mdash; `11Gi` (ceph-block), `12Gi` (local-path), `3Gi` (nfs-client)    |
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
