---
title: WebScrapBook
description: >-
    WebScrapBook is a browser extension and backend server that captures web pages for offline viewing and knowledge organization.
icon: material/book-open-page-variant
---

<h1 align="center">WebScrapBook</h1>

<figure markdown="span">
  ![WebScrapBook](../images/logos/webscrapbook.png){ width="300" .no-image-shadow }
  <figcaption>Browser extension and backend server that captures web pages for offline viewing and knowledge organization.</figcaption>
</figure>

<div align="center">
  <a href="https://webscrapbook.alexlebens.dev" class="md-button md-button--app">WebScrapBook</a>
</div>

</br>

## Notes

[WebScrapBook](https://github.com/danny0838/webscrapbook) is a browser extension and backend server ([PyWebScrapBook](https://github.com/danny0838/PyWebScrapBook)) that allows you to capture web pages and organize them in scrapbooks.

Captured files and scrapbooks are stored directly onto the Synology NAS Share NFS mount (`/volume2/Share/WebScrapBook`), mounted into the container at `/data/share`, with application configuration and working state persisting on Ceph block storage at `/data`.

### Browser Extension Setup

To connect your browser extension to the self-hosted backend:

1. Install the WebScrapBook extension in your browser (Firefox, Chrome, Edge, etc.).
2. Open extension **Options** &rarr; **Server**.
3. Set **Server URL** to:
    ```text
    https://webscrapbook.alexlebens.dev/
    ```
4. Test the connection and save the configuration.

## Deployed Resources

| Component              | Details                                                                          |
| ---------------------- | -------------------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `50Mi` Memory                                                        |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block: data), NFS Share (`webscrapbook-nfs-share`) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`webscrapbook.alexlebens.dev`)                    |
| **Observability**      | Blackbox Probe                                                                   |

## Schedules & Backups

_No automated backup schedules configured for this application (data resides directly on NFS Share)._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `2.10.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/webscrapbook)
- **App Sources:**
    - [github.com/danny0838/webscrapbook](https://github.com/danny0838/webscrapbook)
    - [github.com/danny0838/PyWebScrapBook](https://github.com/danny0838/PyWebScrapBook)
    - [hub.docker.com/r/vsc55/webscrapbook](https://hub.docker.com/r/vsc55/webscrapbook)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
