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
  <a href="https://chat.alexlebens.dev" class="md-button md-button--app">Element</a>
</div>

</br>

## Notes

Element Web provides the primary browser-based client interface for decentralized communication across the [Matrix-Synapse](./matrix-synapse/) homeserver.

### Key Architecture & Features

- **Homeserver Integration:** Pre-configured to route directly to the internal [Matrix-Synapse](./matrix-synapse/) homeserver (`https://matrix.alexlebens.dev`) with homeserver discovery (`alexlebens.dev`).
- **Single Sign-On (SSO):** Configured with immediate SSO redirection (`sso_redirect_options.immediate: true`) integrated with Pocket ID / AlexAuth.
- **Custom Branding:** Homelab-tailored welcome screens, custom dark theme defaults, and branding assets served via `web-assets.alexlebens.dev`.
- **End-to-End Encryption (E2EE):** Full Matrix cross-signing, key backup, and cryptographic verification support for secure group chats and direct messages.
- **Observability:** Health monitored internally (`http://element-web.element-web:80`) and externally (`https://chat.alexlebens.dev`) via Blackbox exporter probes.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `10Mi` Memory                                                                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`chat.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe (`common-helpers`), ServiceMonitor                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.12.30`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/element-web)
- **App Sources:**
    - [github.com/element-hq/element-web](https://github.com/element-hq/element-web)
    - [github.com/element-hq/element-web/pkgs/container/element-web](https://github.com/element-hq/element-web/pkgs/container/element-web)
    - [gitlab.com/ananace/charts/-/tree/master/charts/element-web](https://gitlab.com/ananace/charts/-/tree/master/charts/element-web)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
