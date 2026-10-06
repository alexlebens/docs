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

Excalidraw provides an open-source virtual hand-drawn style whiteboard for creating diagrams, wireframes, and architecture sketches used across documentation and blog posts.

### Key Architecture & Features

- **Authentication via OAuth2-Proxy & Pocket ID:** Protected by an OAuth2-Proxy sidecar running alongside the Excalidraw frontend container, authenticating users against Pocket ID using standard OpenID Connect (OIDC) with PKCE.
- **Client-Side State:** Excalidraw runs as a stateless client-side web application where drawing canvases and diagrams are processed and stored locally in browser storage or exported directly to image/file formats.
- **Observability:** Health is continuously monitored internally (`http://excalidraw.excalidraw:80`) and externally (`https://excalidraw.alexlebens.dev`) via Blackbox exporter probes, with OAuth2-Proxy metrics scraped via `ServiceMonitor` on port `44180`.
- **Homepage Integration:** Automatically discovered on the dashboard under the `Applications` category (`Draw` with weight `400`) via annotations on the `HTTPRoute`.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `20Mi` Memory (`1m`/`10Mi` Excalidraw + `1m`/`10Mi` OAuth2-Proxy)             |
| **Connectivity**       | HTTPRoute via traefik-gateway (`excalidraw.alexlebens.dev`)                              |
| **Authentication**     | Pocket ID (OIDC SSO via `pocket-id-client`), OAuth2-Proxy Sidecar                        |
| **Observability**      | Blackbox Probes (`common-helpers`), ServiceMonitor (`oauth-metrics` port `44180`)         |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.18.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/excalidraw)
- **App Sources:**
    - [github.com/excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)
    - [hub.docker.com/r/excalidraw/excalidraw](https://hub.docker.com/r/excalidraw/excalidraw)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
