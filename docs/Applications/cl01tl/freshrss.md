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
  <a href="https://rss.alexlebens.dev" class="md-button md-button--app">Rss</a>
</div>

</br>

## Notes

RSS reader for various news sites as well as software releases.

A little finicky to set up, predates popular use of containers, but still functions quite well. I mostly use it with an Android app.

## Deployed Resources

| Component              | Details                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `120Mi` Memory                                                               |
| **Storage Requested**  | 6Gi Total &mdash; `6Gi` (ceph-block)                                                    |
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

- **Version:** `1.30.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/freshrss)
- **App Sources:**
    - [github.com/FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS)
    - [hub.docker.com/r/freshrss/freshrss](https://hub.docker.com/r/freshrss/freshrss)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
