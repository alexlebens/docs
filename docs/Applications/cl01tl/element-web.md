---
title: Element Web
description: >-
    Element (formerly known as Vector and Riot) is a Matrix web & desktop client built using the Matrix JS SDK.
icon: simple/element
---

<h1 align="center">Element Web</h1>

<figure markdown="span">
  ![Element Web](/images/logos/element-web.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Element is a Matrix web & desktop client built using the Matrix JS SDK.</figcaption>
</figure>

<div align="center">
  <a href="https://chat.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
</div>

</br>

## Notes

Provides front end for [Matrix-Synapse](./matrix-synapse/). Also available as a mobile app.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `30Mi` Memory                                                                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`chat.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                           |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.12.29`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/element-web)
- **App Sources:**
    - [github.com/element-hq/element-web](https://github.com/element-hq/element-web)
    - [github.com/element-hq/element-web/pkgs/container/element-web](https://github.com/element-hq/element-web/pkgs/container/element-web)
    - [gitlab.com/ananace/charts/-/tree/master/charts/element-web](https://gitlab.com/ananace/charts/-/tree/master/charts/element-web)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
