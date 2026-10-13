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

Mostly to ensure I get to keep videos that may be deleted or removed from YouTube. Also for videos I want to save to watch locally.

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `73m` CPU / `979Mi` Memory                                                           |
| **Storage Requested**  | 42Gi Total &mdash; `41Gi` (ceph-block), `1Gi` (nfs-client)                           |
| **Connectivity**       | HTTPRoute via traefik-gateway (`tubearchivist.alexlebens.dev`), Gluetun VPN (Airvpn) |
| **Database / Cache**   | Valkey Cache                                                                         |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                   |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.5.12`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tubearchivist)
- **App Sources:**
    - [github.com/tubearchivist/tubearchivist](https://github.com/tubearchivist/tubearchivist)
    - [github.com/Brainicism/bgutil-ytdlp-pot-provider](https://github.com/Brainicism/bgutil-ytdlp-pot-provider)
    - [github.com/qdm12/gluetun](https://github.com/qdm12/gluetun)
    - [hub.docker.com/r/bbilly1/tubearchivist](https://hub.docker.com/r/bbilly1/tubearchivist)
    - [hub.docker.com/r/brainicism/bgutil-ytdlp-pot-provider](https://hub.docker.com/r/brainicism/bgutil-ytdlp-pot-provider)
    - [github.com/qdm12/gluetun/pkgs/container/gluetun](https://github.com/qdm12/gluetun/pkgs/container/gluetun)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
