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

Trek is a self-hosted travel and itinerary planner used to organize trips, reservations, places, and budgets with real-time collaboration for family and friends.

### Key Features

- **Trip Planning & Collaboration:** Real-time multi-user editing of itineraries, day plans, expenses, and packing checklists.
- **Tours & Outdoor Routing:** Outdoor routing for hikes, bike rides, paddles, and winter tours featuring 3D terrain flyovers, elevation profiles, and SAC difficulty grading.
- **TREK Studio:** Built-in photo book layout and design studio with automated layout and customizable typography.
- **AI Assistant & Booking Import:** Integrated AI assistant and document parsing connected to cluster AI Gateway (`http://ai-gateway.ai-gateway:8080/v1`) for itinerary suggestions and receipt extraction.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) with native OIDC integration.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `350Mi` Memory                                                               |
| **Storage Requested**  | 7Gi Total &mdash; `7Gi` (ceph-block)                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`trek.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                     |
| **Observability**      | Blackbox Probe                                                                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `10 10 * * 2` |
| VolSync Backups | `10 10 * * 3` |
| VolSync Backups | `10 11 * * 2` |
| VolSync Backups | `10 11 * * 3` |
| VolSync Backups | `20 12 * * *` |
| VolSync Backups | `25 12 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v5.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/trek)
- **App Sources:**
    - [github.com/liketrek/TREK](https://github.com/liketrek/TREK)
    - [hub.docker.com/r/mauriceboe/TREK](https://hub.docker.com/r/mauriceboe/TREK)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
