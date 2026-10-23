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

Works in collaboration with [Lidarr](./lidarr).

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
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/slskd)
- **App Sources:**
    - [github.com/slskd/slskd](https://github.com/slskd/slskd)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [github.com/slskd/slskd/pkgs/container/slskd](https://github.com/slskd/slskd/pkgs/container/slskd)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
