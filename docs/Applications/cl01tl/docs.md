---
title: Docs
description: >-
    Site made with Zensical for hosting documentation on my homelab.
icon: material/book-multiple
---

<h1 align="center">Docs</h1>

<figure markdown="span">
  ![Docs](/images/logos/docs.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A site made with Zensical for hosting documentation on my homelab.</figcaption>
</figure>

<div align="center">
  <a href="https://docs.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://docs.alexlebens.dev" class="md-button md-button--app">Docs</a>
</div>

</br>

!!! note "Tracking With Rybbit"

    This collects analytics and sent to Rybbit at [rybbit.alexlebens.dev](https://rybbit.alexlebens.dev/)

## Notes

It this very site!

Built with Zensical, a successor to Material for MkDocs.

Documentation is written in Markdown with a little HTML. Working on creating scripts to automate some documentation generation.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `80Mi` Memory                                                                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`docs.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                           |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.46.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/docs)
- **App Sources:**
    - [gitea.alexlebens.dev/alexlebens/docs](https://gitea.alexlebens.dev/alexlebens/docs)
    - [zensical.org/](https://zensical.org/)
    - [harbor.alexlebens.dev/harbor/projects/11/repositories/docs](https://harbor.alexlebens.dev/harbor/projects/11/repositories/docs)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
