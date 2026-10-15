---
title: Grocy
description: >-
    ERP beyond your fridge &mdash; self-hosted groceries and household management solution.
icon: material/cart-outline
---

<h1 align="center">Grocy</h1>

<figure markdown="span">
  ![Grocy](/images/logos/grocy.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted web-based groceries and household management solution for tracking pantry inventory, recipes, chores, and equipment.</figcaption>
</figure>

<div align="center">
  <a href="https://grocy.alexlebens.dev" class="md-button md-button--app">Grocy</a>
</div>

</br>

## Notes

Grocy is an open-source web-based ERP (Enterprise Resource Planning) software designed for home and household management, helping organize kitchen inventory, shopping lists, meal prep, and equipment maintenance.

### Key Features

- **Stock & Inventory Management:** Track pantry items, purchase dates, expiration dates, barcodes, and price history with automatic low-stock alerts.
- **Shopping Lists:** Automatically generate shopping lists based on stock thresholds, scheduled recipes, and manually added items.
- **Recipes & Meal Planning:** Define recipes with required ingredients that automatically consume stock when marked as cooked, integrated with weekly meal scheduling.
- **Chores, Tasks & Batteries:** Track recurring household chores, next due dates, battery charge cycles, and equipment instruction manuals.
- **Embedded Database:** Powered by SQLite with persistent state mounted on high-performance Ceph block storage (`ceph-block`).
- **Data Protection:** Multi-tier scheduled backups orchestrated by VolSync with daily snapshots replicated to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Authentication:** Native authentication with built-in user accounts and granular permissions.
- **Observability:** Synthetic health probes monitored by Prometheus Blackbox exporter (`common-helpers`) internally (`http://grocy.grocy:80`) and externally (`https://grocy.alexlebens.dev`), with Homepage service tiles.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `25m` CPU / `128Mi` Memory                             |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`grocy.alexlebens.dev`) |
| **Database / Cache**   | SQLite (Embedded)                                      |
| **Authentication**     | Native Authentication                                  |
| **Observability**      | Blackbox Probe                                         |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `50 10 * * 1` |
| VolSync Backups | `50 8 * * *`  |
| VolSync Backups | `50 9 * * 1`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v4.7.1-ls344`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grocy)
- **App Sources:**
    - [grocy.info](https://grocy.info)
    - [github.com/grocy/grocy](https://github.com/grocy/grocy)
    - [github.com/linuxserver/docker-grocy](https://github.com/linuxserver/docker-grocy)
    - [hub.docker.com/r/linuxserver/grocy](https://hub.docker.com/r/linuxserver/grocy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
