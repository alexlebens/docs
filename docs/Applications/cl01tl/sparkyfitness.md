---
title: SparkyFitness
description: >-
    SparkyFitness - Built for Families. Powered by AI. Track food, fitness, water, and health — together.
icon: material/weight-lifter
---

<h1 align="center">SparkyFitness</h1>

<figure markdown="span">
  ![SparkyFitness](/images/logos/sparkyfitness.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Built for Families. Powered by AI. Track food, fitness, water, and health — together.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

SparkyFitness is a self-hostable, family-oriented fitness and health tracking platform with mobile app synchronization (including Google Fit support) and AI-driven data exploration.

I don't actively rely on it as my primary daily tracker over Google Health, but like [Dawarich](./dawarich.md), it provides an independent, self-hosted archive of personal fitness and biometric metrics.

### Key Features

- **Activity & Workout Tracking:** Logs workouts, exercise routines, strength training, and daily physical activity metrics.
- **Nutrition, Macros & Water Intake:** Comprehensive food tracking with caloric breakdowns, macronutrient distribution, and hydration logging.
- **Mobile App Sync:** Integrates with the SparkyFitness Android mobile client with OAuth deep linking (`sparkyfitnessmobile://oauth-callback`) and Google Fit synchronization.
- **Native Model Context Protocol (MCP):** Exposes an MCP server at `/mcp` (`streamable-http`) enabling AI agents (such as LibreChat) to query, inspect, and analyze personal fitness history conversationally.
- **Single Sign-On (SSO):** Native OpenID Connect authentication via Pocket ID (`AlexAuth`) with group-controlled access.
- **Database Architecture:** Backed by a dedicated CloudNativePG PostgreSQL 18 HA cluster with `uuid-ossp`, `pgcrypto`, and `pg_stat_statements` extensions enabled.
- **Transactional Email:** Routes notifications and system alerts through the in-cluster [Postfix](./postfix.md) SMTP relay.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `45m` CPU / `526Mi` Memory                                     |
| **Storage Requested**  | 27Gi Total &mdash; `15Gi` (ceph-block), `12Gi` (local-path)    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sparkyfitness.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                     |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 25 7 * * *` |
| VolSync Backups  | `5 10 * * 4`   |
| VolSync Backups  | `5 11 * * 4`   |
| VolSync Backups  | `55 11 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.12.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sparkyfitness)
- **App Sources:**
    - [github.com/CodeWithCJ/SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness)
    - [github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-server](https://github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-server)
    - [github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-frontend](https://github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-frontend)
    - [github.com/CodeWithCJ/SparkyFitness/tree/main/helm/chart](https://github.com/CodeWithCJ/SparkyFitness/tree/main/helm/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
