---
title: qBittorrent
description: >-
    qBittorrent is a bittorrent client programmed in C++ / Qt that uses libtorrent.
icon: simple/qbittorrent
---

<h1 align="center">qBittorrent</h1>

<figure markdown="span">
  ![qBittorrent](/images/logos/qbittorrent.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A bittorrent client programmed in C++ / Qt that uses libtorrent.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyf6ipd6eiob?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://qbittorrent.alexlebens.dev" class="md-button md-button--app">Qbittorrent</a>
  <a href="https://qbm.alexlebens.dev" class="md-button md-button--app">Qbm</a>
  <a href="https://qui.alexlebens.dev" class="md-button md-button--app">Qui</a>
</div>

</br>

## Notes

qBittorrent is the central BitTorrent client for the homelab, orchestrating automated downloads across all Servarr applications including [Radarr](./radarr.md), [Sonarr](./sonarr.md), and [Lidarr](./lidarr.md). All torrent peer-to-peer traffic is routed through a dedicated Gluetun VPN container using WireGuard tunnels connected to AirVPN, guaranteeing that external torrent traffic remains isolated and kill-switched from direct homelab egress.

The deployment operates three distinct controllers working in concert:

- **`main` Controller:** Runs qBittorrent behind Gluetun VPN with an OAuth2-Proxy sidecar for SSO authentication, an `esanchezm/prometheus-qbittorrent-exporter` sidecar for telemetry, and a log streaming container.
- **`qbit-manage` Controller:** Automated torrent management daemon with a built-in Web UI secured via native Pocket ID OIDC SSO and backed by persistent Ceph storage, handling unregistered torrent cleanup, stalled tracker tagging, category/tag management, share limits, and notification webhooks via an embedded Apprise API container.
- **`qui` Controller:** Modern alternative web frontend ([qUI](https://github.com/autobrr/qui)) with native Pocket ID OIDC integration, providing a responsive interface for managing active torrents.

### Key Features

- **Isolated VPN Networking:** Torrents download exclusively through a Gluetun WireGuard tunnel configured with AirVPN port forwarding and built-in killswitch firewall rules.
- **Automated Torrent Curation:** [qbit-manage](https://github.com/StuffAnThings/qbit_manage) continuously monitors downloads, cleans up orphans, categorizes releases, and enforces ratio/seeding rules, with an interactive Web UI at `qbm.alexlebens.dev`.
- **Alternative Web Interface:** Deploys [qUI](https://github.com/autobrr/qui) alongside the native WebUI, enabling quick mobile-friendly management and unified instance inspection.
- **Authentication & SSO:** Native qBittorrent Web UI access is protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar, while both qUI and qBit Manage utilize native OIDC SSO against Pocket ID.
- **Notification Pipeline:** Dispatches alert webhooks through an Apprise container integrated with the homelab notification mesh.
- **Tiered Backups:** Application configurations and torrent resume states backed up across Ceph storage using VolSync targets across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Prometheus metrics collected from `prometheus-qbittorrent-exporter`, `oauth2-proxy`, and `qui` endpoints, scraped via dedicated `ServiceMonitor` definitions and visualized in Grafana.

## Deployed Resources

| Component              | Details                                                                                                                    |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `876m` CPU / `2.8Gi` Memory                                                                                                |
| **Storage Requested**  | 5Gi Total &mdash; `2Gi` (ceph-block), `1Gi` (ceph-filesystem), `2Gi` (nfs-client)                                          |
| **Connectivity**       | HTTPRoute via traefik-gateway (`qbittorrent.alexlebens.dev, qbm.alexlebens.dev, qui.alexlebens.dev`), Gluetun VPN (Airvpn) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                                                          |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `0 10 * * 0`  |
| VolSync Backups | `0 11 * * *`  |
| VolSync Backups | `0 11 * * 0`  |
| VolSync Backups | `50 10 * * *` |
| VolSync Backups | `55 10 * * *` |
| VolSync Backups | `55 10 * * 5` |
| VolSync Backups | `55 10 * * 6` |
| VolSync Backups | `55 9 * * 5`  |
| VolSync Backups | `55 9 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `5.3.2_v2.1.3-ls496`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/qbittorrent)
- **App Sources:**
    - [github.com/qbittorrent/qBittorrent](https://github.com/qbittorrent/qBittorrent)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [github.com/esanchezm/prometheus-qbittorrent-exporter](https://github.com/esanchezm/prometheus-qbittorrent-exporter)
    - [github.com/StuffAnThings/qbit_manage](https://github.com/StuffAnThings/qbit_manage)
    - [github.com/caronc/apprise](https://github.com/caronc/apprise)
    - [github.com/autobrr/qui](https://github.com/autobrr/qui)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-qbittorrent/pkgs/container/qbittorrent](https://github.com/linuxserver/docker-qbittorrent/pkgs/container/qbittorrent)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [hub.docker.com/r/esanchezm/prometheus-qbittorrent-exporter](https://hub.docker.com/r/esanchezm/prometheus-qbittorrent-exporter)
    - [github.com/stuffanthings/qbit_manage/pkgs/container/qbit_manage](https://github.com/stuffanthings/qbit_manage/pkgs/container/qbit_manage)
    - [github.com/caronc/apprise-api/pkgs/container/apprise](https://github.com/caronc/apprise-api/pkgs/container/apprise)
    - [github.com/autobrr/qui/pkgs/container/qui](https://github.com/autobrr/qui/pkgs/container/qui)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
