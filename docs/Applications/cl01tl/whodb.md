---
title: WhoDB
description: >-
    A lightweight next-gen data explorer - Postgres, MySQL, SQLite, MongoDB, Redis, MariaDB, Elastic Search, and Clickhouse with Chat interface.
icon: material/database-eye
---

<h1 align="center">WhoDB</h1>

<figure markdown="span">
  ![WhoDB](/images/logos/whodb.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A lightweight next-gen data explorer - Postgres, MySQL, SQLite, MongoDB, Redis, MariaDB, Elastic Search, and Clickhouse with Chat interface.</figcaption>
</figure>

<div align="center">
  <a href="https://whodb.alexlebens.dev" class="md-button md-button--app">Whodb</a>
</div>

</br>

## Notes

Connects to PostgreSQL as a GUI for reviewing databases. Used if I need to see specific data or manipulate the database content. I generally prefer this to running SQL commands for short stuff.

Has AI features, but I don't know why.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory                               |
| **Connectivity**       | HTTPRoute via traefik-gateway (`whodb.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                     |
| **Observability**      | Blackbox Probe, ServiceMonitor                         |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.136.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/whodb)
- **App Sources:**
    - [github.com/clidey/whodb](https://github.com/clidey/whodb)
    - [hub.docker.com/r/clidey/whodb](https://hub.docker.com/r/clidey/whodb)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
