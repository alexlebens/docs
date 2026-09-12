---
title: PixelProbe
description: >-
    PixelProbe - Advanced media integrity scanning and corruption detection for video, audio, and image libraries.
icon: material/file-video-outline
---

<h1 align="center">PixelProbe</h1>

<figure markdown="span">
  ![PixelProbe](../images/logos/pixelprobe.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Advanced media integrity scanning and corruption detection for video, audio, and image libraries.</figcaption>
</figure>

<div align="center">
  <a href="https://pixelprobe.alexlebens.dev" class="md-button md-button--app">PixelProbe</a>
</div>

</br>

## Notes

PixelProbe validates video, image, and audio files across media libraries using FFmpeg, ImageMagick, and PIL/Pillow. It detects file damage, corrupt streams, decoder errors, and bitrot via a rolling integrity queue with background Celery workers.

- Deployed with OAuth2-Proxy in front of the web UI via Pocket-ID OIDC.
- Backed by CloudNative-PG PostgreSQL (v18) and Valkey for Celery task queuing.
- Storage is mounted read-only from Synology NFS (`/volume2/Storage` to `/mnt/store`).

### Notifications

Notifications are configured through the API (or Settings UI), not environment variables. A **provider** defines where messages go, and a **rule** maps an event to a provider:

- **Provider Types:** `pushover`, `ntfy`, `webhook`, `email`.
- **Available Event Types:** `scan_start`, `scan_complete`, `scan_failed`, `scan_missed`, `corruption_found`, `bitrot_suspected`, `user_added`, `user_deleted`, `api_key_added`, `api_key_deleted`, `auth_failed`.

## Sources

- **Version:** `2.8.11`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pixelprobe)
- **App Sources:**
    - [github.com/ttlequals0/PixelProbe](https://github.com/ttlequals0/PixelProbe)
    - [hub.docker.com/r/ttlequals0/pixelprobe](https://hub.docker.com/r/ttlequals0/pixelprobe)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
