---
title: Tube Archivist
description: >-
    Your self hosted YouTube media server.
icon: simple/youtube
---

<h1 align="center">Tube Archivist</h1>

<figure markdown="span">
  ![Tube Archivist](/images/logos/tube-archivist.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Tube Archivist](/images/logos/tube-archivist-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Your self hosted YouTube media server.</figcaption>
</figure>

<div align="center">
  <a href="https://tubearchivist.alexlebens.dev" class="md-button md-button--app">Tubearchivist</a>
</div>

</br>

## Notes

Tube Archivist functions as the homelab's dedicated YouTube indexing and media archiving server. It is primarily deployed to automatically preserve subscribed channels, download queues, and selected videos locally—safeguarding against content takedowns, unlisted/deleted videos, or creator channel removals.

### Key Workloads & Architecture

- **Tube Archivist Server (`bbilly1/tubearchivist:v0.6.0`)**: Main application pod running Django and Celery background workers. In v0.6.0, media and artwork are served natively by the application on port `24000` (overriding default 8000 via `TA_PORT` to avoid conflict with Gluetun's control server), completely eliminating the legacy bundled Nginx server.
- **Gluetun VPN Sidecar (`ghcr.io/qdm12/gluetun:v3.41.3`)**: Routes outgoing media downloads over an AirVPN WireGuard tunnel to protect cluster IP identity and mitigate YouTube rate-limiting.
- **Proof-of-Origin Sidecar (`brainicism/bgutil-ytdlp-pot-provider:2.0.2`)**: An in-pod sidecar serving automated Proof-of-Origin (PO) tokens on port `4416` to `yt-dlp`, preventing YouTube bot-detection blocks and `403 Forbidden` errors.
- **OAuth2 Proxy Sidecar (`quay.io/oauth2-proxy/oauth2-proxy:v7.15.5`)**: Secures incoming HTTP traffic via Pocket ID (OIDC SSO), passing authenticated identity headers (`X-Forwarded-User`) while preserving anonymous access for static assets and API tokens.
- **Elasticsearch Exporter (`elasticsearch-exporter:v1.11.0`)**: Dedicated companion deployment exposing Elasticsearch cluster performance and storage metrics to Prometheus.

### Database & Search Backend

- **Elasticsearch (`elasticsearch-tubearchivist`)**: 2-node HA Elasticsearch 9.5.5 cluster managed by ECK (`elasticsearch.k8s.elastic.co`), storing video metadata, channel indexes, subtitles, and full-text search indexes.
- **Valkey (`tubearchivist-valkey`)**: HA Valkey cluster acting as the Redis message broker and task queue for Celery background downloads.

### Storage & Media Mounts

- **Application Cache (`/cache`)**: 40Gi `ceph-block` PVC mounted with `fsGroup: 1000` storing the internal SQLite database (`db.sqlite3`), video thumbnails, download queue stages, and channel icons.
- **Video Archive (`/youtube`)**: Synology NFS share (`tubearchivist-nfs-storage`) mapped to `/volume1/Data/TubeArchivist` where full resolution MP4 files, audio streams, and user subtitles reside.

### Authentication & Observability

- **Single Sign-On**: Managed declaratively through the `pocket-id-client` subchart dependency, integrating with Pocket ID via OAuth2-Proxy.
- **Observability**: Monitored by continuous internal and external Blackbox availability probes (`http_2xx`) via `common-helpers`, and Prometheus `ServiceMonitor` resources scraping OAuth2-Proxy and Elasticsearch exporter metrics.

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `61m` CPU / `1002Mi` Memory                                                          |
| **Storage Requested**  | 60Gi Total &mdash; `60Gi` (ceph-block: 40Gi cache + 20Gi ES), NFS (Synology archive) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`tubearchivist.alexlebens.dev`), Gluetun VPN (Airvpn) |
| **Database / Cache**   | Elasticsearch 9.5.5, Valkey Cache                                                    |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                   |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.6.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tubearchivist)
- **App Sources:**
    - [github.com/tubearchivist/tubearchivist](https://github.com/tubearchivist/tubearchivist)
    - [github.com/Brainicism/bgutil-ytdlp-pot-provider](https://github.com/Brainicism/bgutil-ytdlp-pot-provider)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [hub.docker.com/r/bbilly1/tubearchivist](https://hub.docker.com/r/bbilly1/tubearchivist)
    - [hub.docker.com/r/brainicism/bgutil-ytdlp-pot-provider](https://hub.docker.com/r/brainicism/bgutil-ytdlp-pot-provider)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
