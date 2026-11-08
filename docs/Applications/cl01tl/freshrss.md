---
title: FreshRSS
description: >-
    FreshRSS is a self-hosted RSS feed aggregator. It is lightweight, easy to work with, powerful, customizable, and has been translated into many languages.
icon: simple/freshrss
---

<h1 align="center">FreshRSS</h1>

<figure markdown="span">
  ![FreshRSS](/images/logos/freshrss.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![FreshRSS](/images/logos/freshrss-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted RSS feed aggregator. It is lightweight, easy to work with, powerful, customizable, and has been translated into many languages.</figcaption>
</figure>

<div align="center">
  <a href="https://rss.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://rss.alexlebens.dev/i/" class="md-button md-button--app">Rss</a>
  <a href="https://rss.alexlebens.dev" class="md-button md-button--app">Rss</a>
</div>

</br>

## Notes

FreshRSS serves as the homelab's self-hosted RSS and Atom feed aggregator, providing a centralized hub for following news outlets, blogs, and software release feeds across web and mobile readers.

### Key Features

- **Web Server (`main`)**: PHP/Apache container serving the FreshRSS web interface and Google Reader API (`/api/greader.php`) endpoints for mobile clients (e.g. FocusReader, Read You, FeedMe).
- **Scheduled Feed Refresh**: Built-in cron execution (`CRON_MIN: "13,43"`) periodically fetching new articles and keeping feeds synchronized twice per hour.
- **Database Engine**: Backed by a dedicated CloudNativePG PostgreSQL 18 cluster with automated continuous WAL archiving and daily scheduled backups.
- **Authentication & SSO**: Native OpenID Connect (OIDC) authentication integrated with Pocket ID via the `pocket-id-client` subchart, supporting PKCE and automatic user provisioning.

### Automated Extension Management

Community extensions are automatically downloaded, extracted, and pinned directly into the persistent extensions storage volume via a unified installation script (`scripts/install-extension.sh`) mounted from the `freshrss-scripts` ConfigMap. InitContainers execute this script parameterized via container environment variables (`EXTENSION_NAME`, `EXTENSION_REPO`, `EXTENSION_VERSION`):

- **`xExtension-ReadingTime`**: Calculates and displays estimated reading times across articles.
- **`xExtension-AF-Readability`**: Fetches full-text content and readability views for truncated RSS feeds.
- **`xExtension-FeedDigest`**: Aggregates and structures periodic digest summaries of high-volume feeds (includes automated metadata patch).

### Storage & State Protection

- **Application Data (`/var/www/FreshRSS/data`)**: 5Gi `ceph-block` PVC storing configuration, user database caches, and session data.
- **Extensions Storage (`/var/www/FreshRSS/extensions`)**: 1Gi `ceph-block` PVC storing installed and active extensions.
- **VolSync Replication**: Application data is backed up using the VolSync v3 tiered schedule pattern across local daily snapshots (Tier A), weekly NAS replication (Tier C), and weekly Backblaze B2 storage (Tier D).

## Deployed Resources

| Component              | Details                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `70m` CPU / `416Mi` Memory                                                              |
| **Storage Requested**  | 18Gi Total &mdash; `6Gi` (ceph-block), `12Gi` (local-path)                              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`rss.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                              |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                          |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 15 5 * * *` |
| VolSync Backups  | `25 8 * * *`   |
| VolSync Backups  | `35 10 * * 4`  |
| VolSync Backups  | `35 9 * * 4`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.30.4`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/freshrss)
- **App Sources:**
    - [github.com/FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS)
    - [hub.docker.com/r/freshrss/freshrss](https://hub.docker.com/r/freshrss/freshrss)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
