---
title: Blog
description: >-
    Personal site made with Astro for blogging and information about myself.
icon: material/post
---

<h1 align="center">Blog</h1>

<figure markdown="span">
  ![Blog](/images/logos/blog.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Personal site made with Astro for blogging and information about myself.</figcaption>
</figure>

<div align="center">
  <a href="https://blog.alexlebens.dev" class="md-button md-button--app">Blog</a>
  <a href="https://www.alexlebens.dev" class="md-button md-button--app">Www</a>
</div>

</br>

!!! note "Tracking With Rybbit"

    This collects analytics and sent to Rybbit at [rybbit.alexlebens.dev](https://rybbit.alexlebens.dev/)

## Notes

Built with Astro. Migrated to using local Markdown instead of Directus. Contains blog, career with resume, and about me pages.

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `11m` CPU / `70Mi` Memory                                                                                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`blog.alexlebens.dev, www.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                               |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.49.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/blog)
- **App Sources:**
    - [gitea.alexlebens.dev/alexlebens/blog](https://gitea.alexlebens.dev/alexlebens/blog)
    - [github.com/withastro/astro](https://github.com/withastro/astro)
    - [harbor.alexlebens.dev/harbor/projects/11/repositories/blog](https://harbor.alexlebens.dev/harbor/projects/11/repositories/blog)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
