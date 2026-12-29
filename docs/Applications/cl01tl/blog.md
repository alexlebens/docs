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

Personal portfolio, photography gallery, and technical blog built with [Astro](https://astro.build) and served via a standalone [Bun](https://bun.sh) container runtime. Content is authored directly in local [MDX](https://mdxjs.com) (migrated away from headless CMS Directus) with fully automated CI/CD and container delivery.

### Key Features

- **Frontend & Styling:** Built on Astro with **Tailwind CSS v4** (`@tailwindcss/vite`), Fontsource Inter, and **Swup** (`@swup/astro`) enabling smooth, animated client-side page transitions, route prefetching, and asset caching.
- **Content Pipeline:** Local MDX collections with automated reading time estimation, Shiki syntax highlighting, and dynamic RSS/sitemap feeds.
- **Media & Gallery:** Sharp image processing pipeline paired with **PhotoSwipe** for full-screen photo reels and responsive image delivery.
- **Runtime & Deployment:** Containerized with a multi-stage `Dockerfile` using the lightweight Alpine Bun runtime, listening on port `4321` behind Traefik gateway and a companion Cloudflare Tunnel.
- **CI/CD:** Managed via **GitLab CI** (`.gitlab-ci.yml`) on the Kubernetes runner, with versioning handled by
  `semantic-release` and production images built with the shared `buildkitd` service in `gitlab` and published to
  Harbor (`harbor.alexlebens.dev/images/blog`).
- **Privacy Analytics:** Client-side privacy-first web analytics delivered directly to self-hosted [Rybbit](./rybbit.md).

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `15m` CPU / `630Mi` Memory                                                                                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`blog.alexlebens.dev, www.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                               |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.60.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/blog)
- **App Sources:**
    - [gitlab.alexlebens.dev/homelab/blog](https://gitlab.alexlebens.dev/homelab/blog)
    - [github.com/withastro/astro](https://github.com/withastro/astro)
    - [harbor.alexlebens.dev/harbor/projects/11/repositories/blog](https://harbor.alexlebens.dev/harbor/projects/11/repositories/blog)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
