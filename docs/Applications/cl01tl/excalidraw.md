---
title: Excalidraw
description: >-
    Excalidraw is an open source virtual hand-drawn style whiteboard.
icon: simple/excalidraw
---

<h1 align="center">Excalidraw</h1>

<figure markdown="span">
  ![Excalidraw](/images/logos/excalidraw.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source virtual hand-drawn style whiteboard.</figcaption>
</figure>

<div align="center">
  <a href="https://excalidraw.alexlebens.dev" class="md-button md-button--app">Excalidraw</a>
</div>

## Notes

Used to make diagrams and other sketches, mostly in blog posts and documentation.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `10Mi` Memory                                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`excalidraw.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                          |
| **Observability**      | Blackbox Probe, ServiceMonitor                              |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.18.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/excalidraw)
- **App Sources:**
    - [github.com/excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)
    - [hub.docker.com/r/excalidraw/excalidraw](https://hub.docker.com/r/excalidraw/excalidraw)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
