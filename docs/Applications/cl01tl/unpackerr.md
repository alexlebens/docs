---
title: Unpackerr
description: >-
    Extracts downloads for Radarr, Sonarr, Lidarr, Readarr, and/or a Watch folder - Deletes extracted files after import.
icon: material/archive
---

<h1 align="center">Unpackerr</h1>

<figure markdown="span">
  ![Unpackerr](/images/logos/unpackerr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Extracts downloads for Radarr, Sonarr, Lidarr, Readarr, and/or a Watch folder - Deletes extracted files after import.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyfwn2pokqoc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://unpackerr.alexlebens.dev" class="md-button md-button--app">Unpackerr</a>
</div>

</br>

## Notes

Unpackerr is an automated archive extraction companion for the Starr stack (Sonarr, Radarr, Lidarr). It monitors download queues across each application, extracts completed archives (such as zip, rar, 7z, tar, gz, iso), and coordinates cleanup of extracted files after successful import.

Starting in version 1.0.0, Unpackerr features a native Web UI and HTTP API for inspecting live extraction queues, queue history, operational logs, and settings.

### Key Features

- **Automated Archive Extraction:** Automatically detects and extracts archived downloads for Sonarr, Radarr, and Lidarr without manual intervention.
- **Built-in Web UI:** Native web dashboard on port `5656` displaying live extraction queues, historical stats, application logs, and runtime settings.
- **Reverse Proxy Authentication:** Integrated with Pocket ID (OIDC SSO) via an OAuth2-Proxy sidecar using trusted `webauth:X-Forwarded-User` headers.
- **Security & Extraction Bounds:** Enforces safe extraction ratios and path-traversal protections via the upgraded `xtractr` library.
- **Observability:** Health monitored via synthetic Blackbox HTTP probes and telemetry exported to Prometheus via ServiceMonitor and Grafana dashboards.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `11m` CPU / `40Mi` Memory                                  |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (nfs-client)                       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`unpackerr.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard          |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `vv1.0.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/unpackerr)
- **App Sources:**
    - [github.com/Unpackerr/unpackerr](https://github.com/Unpackerr/unpackerr)
    - [hub.docker.com/r/golift/unpackerr](https://hub.docker.com/r/golift/unpackerr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
