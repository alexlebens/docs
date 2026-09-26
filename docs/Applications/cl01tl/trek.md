---
title: Trek
description: >-
    A self-hosted travel/trip planner with real-time collaboration, interactive maps, PWA support, SSO, budgets, packing lists, and more.
icon: material/wallet-travel
---

<h1 align="center">Trek</h1>

<figure markdown="span">
  ![Trek](/images/logos/trek.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Trek](/images/logos/trek-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted travel/trip planner with real-time collaboration, interactive maps, PWA support, SSO, budgets, packing lists, and more.</figcaption>
</figure>

<div align="center">
  <a href="https://trek.alexlebens.dev" class="md-button md-button--app">Trek</a>
</div>

</br>

## Notes

Testing out to see if it's useful to plan and organize trips. If it works then I'll share with family.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `26m` CPU / `120Mi` Memory                                                               |
| **Storage Requested**  | 7Gi Total &mdash; `7Gi` (ceph-block)                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`trek.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `15 12 * * *` |
| VolSync Backups | `10 11 * * 1` |
| VolSync Backups | `10 10 * * 1` |
| VolSync Backups | `20 12 * * *` |
| VolSync Backups | `10 11 * * 2` |
| VolSync Backups | `10 10 * * 2` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v4.3.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/trek)
- **App Sources:**
    - [github.com/liketrek/TREK](https://github.com/liketrek/TREK)
    - [hub.docker.com/r/mauriceboe/TREK](https://hub.docker.com/r/mauriceboe/TREK)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
