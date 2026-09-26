---
title: BentoPDF
description: >-
    Privacy-first, client-side PDF toolkit to manipulate, edit, merge, split, and convert PDF files directly in your browser.
icon: material/file-pdf-box
---

<h1 align="center">BentoPDF</h1>

<figure markdown="span">
  ![BentoPDF](/images/logos/bentopdf.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A privacy-first, client-side PDF toolkit to manipulate, edit, merge, split, and convert PDF files directly in your browser with zero server uploads.</figcaption>
</figure>

<div align="center">
  <a href="https://bentopdf.alexlebens.dev" class="md-button md-button--app">Bentopdf</a>
</div>

</br>

## Notes

BentoPDF provides a comprehensive set of utilities for manipulating PDF files entirely client-side. Files are never uploaded to a backend server, ensuring privacy and fast in-browser processing.

Key capabilities include:

- **Organize & Edit:** Merge, split, rotate, reorder, and remove pages.
- **Convert:** Convert between PDF and image formats (PNG/JPEG), HTML to PDF, Markdown to PDF, and archival PDF/A formatting.
- **Security & Optimization:** Sanitize PDFs (strip scripts/metadata), password protect, decrypt, compress, and linearize for web optimization.
- **Authentication:** Protected behind Pocket-ID OIDC via OAuth2-Proxy sidecar.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `10Mi` Memory                                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`bentopdf.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                        |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `latest`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/bentopdf)
- **App Sources:**
    - [github.com/goodtab/bentopdf](https://github.com/goodtab/bentopdf)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [hub.docker.com/r/bentopdf/bentopdf](https://hub.docker.com/r/bentopdf/bentopdf)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
