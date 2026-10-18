---
title: MediaLyze
description: >-
    Self-hosted media library analysis for large video collections.
icon: material/multimedia
---

<h1 align="center">MediaLyze</h1>

<figure markdown="span">
  ![MediaLyze](/images/logos/medialyze.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![MediaLyze](/images/logos/medialyze-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted media library analysis for large video collections.</figcaption>
</figure>

<div align="center">
  <a href="https://medialyze.alexlebens.dev" class="md-button md-button--app">MediaLyze</a>
</div>

</br>

## Notes

MediaLyze scans and analyzes large media libraries (movies, series, music), extracting in-depth audio/video codec metadata, bitrate statistics, and resolution profiles into a normalized SQLite database with a clean web interface.

### Key Features

- **Media Library Analysis:** Deep technical scanning using ffprobe to index audio and video streams, codecs, container formats, bitrates, and language tracks.
- **Library Compatibility & Quality Profiles:** Compares collection metadata against defined playback client capabilities and formats to detect playback bottlenecks.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) via OAuth2-Proxy sidecar.
- **Persistent Storage:** Local application database stored on Ceph block storage (`medialyze-data`) with read-only access to Synology NFS media (`medialyze-nfs-storage`).
- **Data Protection:** Multi-tier scheduled backups orchestrated by VolSync replicating configuration snapshots to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Observability:** Health monitoring via synthetic Blackbox probes and OAuth2-Proxy metrics via Prometheus ServiceMonitor.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `11m` CPU / `170Mi` Memory                                 |
| **Storage Requested**  | 2Gi Total &mdash; `1Gi` (ceph-block), `1Gi` (nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`medialyze.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `50 10 * * 0` |
| VolSync Backups | `50 9 * * *`  |
| VolSync Backups | `50 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.19.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/medialyze)
- **App Sources:**
    - [github.com/frederikemmer/MediaLyze](https://github.com/frederikemmer/MediaLyze)
    - [github.com/frederikemmer/MediaLyze/pkgs/container/medialyze](https://github.com/frederikemmer/MediaLyze/pkgs/container/medialyze)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
