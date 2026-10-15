---
title: Homepage
description: >-
    A highly customizable homepage (or startpage / application dashboard) with Docker and service API integrations.
icon: simple/homepage
---

<h1 align="center">Homepage</h1>

<figure markdown="span">
  ![Homepage](/images/logos/homepage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A highly customizable homepage (or startpage / application dashboard) with Docker and service API integrations.</figcaption>
</figure>

<div align="center">
  <a href="https://home.alexlebens.dev" class="md-button md-button--app">Home</a>
</div>

</br>

## Notes

Provides links and status dots for all deployed apps.

Do not set to RollingUpdate or use multiple replicas. Has some kind of loading issue when doing so.

## Deployed Resources

| Component              | Details                                               |
| ---------------------- | ----------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `300Mi` Memory                           |
| **Connectivity**       | HTTPRoute via traefik-gateway (`home.alexlebens.dev`) |
| **Observability**      | Blackbox Probe                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.5.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/homepage)
- **App Sources:**
    - [github.com/gethomepage/homepage](https://github.com/gethomepage/homepage)
    - [github.com/gethomepage/homepage/pkgs/container/homepage](https://github.com/gethomepage/homepage/pkgs/container/homepage)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
