---
title: OmniTools
description: >-
    Self-hosted collection of powerful web-based tools for everyday tasks. No ads, no tracking, just fast, accessible utilities right from your browser!
icon: material/tools
---

<h1 align="center">OmniTools</h1>

<figure markdown="span">
  ![OmniTools](/images/logos/omnitools.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted collection of powerful web-based tools for everyday tasks. No ads, no tracking, just fast, accessible utilities right from your browser!</figcaption>
</figure>

<div align="center">
  <a href="https://omni-tools.alexlebens.dev" class="md-button md-button--app">Omni Tools</a>
</div>

</br>

## Notes

A variety of useful tools for random things. No need to search obscure websites or download various different apps.

The hardest part is remembering the things it can do. Images, video, audio, text, math, etc.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `10Mi` Memory                                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`omni-tools.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                          |
| **Observability**      | Blackbox Probe, ServiceMonitor                              |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.7.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/omni-tools)
- **App Sources:**
    - [github.com/iib0011/omni-tools](https://github.com/iib0011/omni-tools)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [hub.docker.com/r/iib0011/omni-tools](https://hub.docker.com/r/iib0011/omni-tools)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
