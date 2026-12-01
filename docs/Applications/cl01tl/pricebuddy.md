---
title: PriceBuddy
description: >-
    PriceBuddy is a self-hosted price tracker and product availability monitor with automated scraping and notifications.
icon: material/tag-multiple
---

<h1 align="center">PriceBuddy</h1>

<figure markdown="span">
  ![PriceBuddy](/images/logos/pricebuddy.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted price tracker and product availability monitor.</figcaption>
</figure>

<div align="center">
  <a href="https://pricebuddy.alexlebens.dev" class="md-button md-button--app">Pricebuddy</a>
</div>

</br>

## Notes

PriceBuddy tracks product prices and stock availability across online stores using configurable scraping strategies, a dedicated SeleniumBase headless browser sidecar (`jez500/seleniumbase-scrapper`), and optional AI-assisted price extraction and rule healing.

### Key Features

- **Dedicated MariaDB Cluster:** Backed by an in-cluster MariaDB database managed via the MariaDB Operator, with physical S3 backups replicated across Tier A, Tier C, and Tier D.
- **Headless Browser Scraper:** Pairs the main application with a dedicated `pricebuddy-scraper` (`jez500/seleniumbase-scrapper`) deployment for JavaScript-heavy storefronts.
- **AI Gateway Integration:** Pre-wired with `OPENAI_URL` (`http://ai-gateway.ai-gateway:8080/v1`) and `OPENAI_API_KEY` (via `homelab-virtual-key` in OpenBao) for AI-assisted price extraction and self-healing scraping rules.
- **Notifications & Search:** Supports push notifications via `ntfy` and product discovery via `searxng-api` (`http://searxng-api.searxng:8080`), configured in the PriceBuddy Admin Settings UI.
- **Storage & Backups:** Application storage mounted on Ceph block storage (`pricebuddy-storage`) with scheduled VolSync backups.
- **Observability & Health:** Monitored by synthetic Blackbox availability probes (`common-helpers`) internally (`http://pricebuddy.pricebuddy:80`) and externally (`https://pricebuddy.alexlebens.dev`), with Homepage discovery.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `25m` CPU / `450Mi` Memory                                  |
| **Storage Requested**  | 10Gi Total &mdash; `5Gi` (ceph-block), `5Gi` (local-path)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`pricebuddy.alexlebens.dev`) |
| **Database / Cache**   | MariaDB                                                     |
| **Observability**      | Blackbox Probe                                              |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `40 10 * * *` |
| VolSync Backups | `55 10 * * 3` |
| VolSync Backups | `55 9 * * 3`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.0.60`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pricebuddy)
- **App Sources:**
    - [pricebuddy.jez.me](https://pricebuddy.jez.me)
    - [github.com/jez500/pricebuddy](https://github.com/jez500/pricebuddy)
    - [hub.docker.com/r/jez500/pricebuddy](https://hub.docker.com/r/jez500/pricebuddy)
    - [hub.docker.com/r/jez500/seleniumbase-scrapper](https://hub.docker.com/r/jez500/seleniumbase-scrapper)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
