---
title: Mealie
description: >-
    Self-hosted recipe manager and meal planner with automatic import, shopping lists, and meal scheduling.
icon: material/silverware-fork-knife
---

<h1 align="center">Mealie</h1>

<figure markdown="span">
  ![Mealie](../images/logos/mealie.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted recipe manager and meal planner with automatic recipe import, meal planning, and shopping lists.</figcaption>
</figure>

<div align="center">
  <a href="https://mealie.alexlebens.dev" class="md-button md-button--app">Mealie</a>
</div>

</br>

## Notes

Mealie is a self-hosted recipe manager and meal planner designed to simplify grocery shopping and dinner planning.

Key features include:

- **Automatic Recipe Scraper:** Import recipes seamlessly from hundreds of popular websites and food blogs using URL scraping.
- **Fuzzy Search:** Powered by a dedicated PostgreSQL database with the `pg_trgm` extension for fast, typo-tolerant search across ingredients and recipe steps.
- **Meal Planning & Shopping Lists:** Interactive calendar for scheduling meals and automatically generating categorized shopping lists from recipe ingredients.
- **Authentication:** Integrated with Pocket ID for Single Sign-On (SSO) using PKCE.
- **Database:** Dedicated CloudNativePG PostgreSQL 18 cluster with scheduled daily backups to Garage S3.
- **Storage & Backups:** 10Gi Ceph Block volume for recipe media and assets, backed up daily and weekly via VolSync Restic replication.
- **Connectivity:** Routed via Traefik Gateway API.

## Deployed Resources

| Component              | Details                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `256Mi` Memory                                                                   |
| **Storage Requested**  | `10Gi` (ceph-block)                                                                          |
| **Connectivity**       | HTTPRoute via traefik-gateway (`mealie.alexlebens.dev`)                                      |
| **Database**           | CloudNativePG (PostgreSQL 18 with `pg_trgm`)                                                 |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                         |
| **Observability**      | Blackbox Probe                                                                               |

## Schedules & Backups

| Job Type         | Schedule         |
| ---------------- | ---------------- |
| Postgres Backups | `0 20 4 * * *`   |
| VolSync Backups  | `30 11 * * *`    |
| VolSync Backups  | `0 11 * * 6`     |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `v3.27.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/mealie)
- **App Sources:**
    - [github.com/mealie-recipes/mealie](https://github.com/mealie-recipes/mealie)
    - [github.com/mealie-recipes/mealie/pkgs/container/mealie](https://github.com/mealie-recipes/mealie/pkgs/container/mealie)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
