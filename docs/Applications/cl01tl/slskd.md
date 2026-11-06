---
title: slskd
description: >-
    A modern client-server application for the Soulseek file sharing network.
icon: material/table-arrow-right
---

<h1 align="center">slskd</h1>

<figure markdown="span">
  ![slskd](/images/logos/slskd.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A modern client-server application for the Soulseek file sharing network.</figcaption>
</figure>

<div align="center">
  <a href="https://slskd.alexlebens.dev" class="md-button md-button--app">Slskd</a>
</div>

</br>

## Notes

slskd is a modern, headless client-server application for the Soulseek peer-to-peer file-sharing network. It enables searching, downloading, and sharing audio tracks and rare releases across the decentralized Soulseek community.

In the homelab, slskd is integrated downstream of [Lidarr](./lidarr.md) to locate rare music releases unavailable on traditional torrent trackers. All Soulseek peer-to-peer network traffic is routed through a dedicated Gluetun VPN container using WireGuard tunnels connected to AirVPN, ensuring traffic remains fully isolated with automated killswitch rules.

### Key Features

- **Isolated VPN Networking:** Connects to Soulseek exclusively through a Gluetun WireGuard tunnel configured with AirVPN port forwarding and firewall killswitch isolation.
- **Music Stack Integration:** Operates in harmony with [Lidarr](./lidarr.md) and media processors for music discovery and automated library imports into NFS storage.
- **Authentication & SSO:** Web interface protected behind Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar.
- **Observability:** Metrics collected via slskd HTTP and OAuth2-Proxy endpoints scraped by Prometheus `ServiceMonitor`, paired with synthetic Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                                      |
| ---------------------- | ---------------------------------------------------------------------------- |
| **Compute (Requests)** | `101m` CPU / `420Mi` Memory                                                  |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (nfs-client)                                         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`slskd.alexlebens.dev`), Gluetun VPN (Airvpn) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                               |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.26.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/slskd)
- **App Sources:**
    - [github.com/slskd/slskd](https://github.com/slskd/slskd)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [github.com/slskd/slskd/pkgs/container/slskd](https://github.com/slskd/slskd/pkgs/container/slskd)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
