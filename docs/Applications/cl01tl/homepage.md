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

Homepage serves as the unified application dashboard and landing page for the homelab, displaying quick-access links, live service status indicators, and integrated system widgets.

Do not set to RollingUpdate or use multiple replicas. Has an upstream state synchronization issue when running multiple concurrent instances; deployment uses `Recreate` strategy.

Configuration of services should always be handled dynamically via Kubernetes annotations (e.g. `gethomepage.dev/*` on `HTTPRoute` or `Service` manifests) rather than statically defined in `services.yaml`.

### Key Features

- **Annotation-Driven Service Discovery:** Services and application tiles should be configured via Kubernetes annotations (`gethomepage.dev/enabled`, `name`, `group`, `icon`, `siteMonitor`, `widget.*`) directly on `HTTPRoute` or `Service` manifests for automated discovery.
- **Centralized Service Portal:** Categorizes homelab services (Media, Automation, Platform, Storage) with live HTTP health indicators and custom service icons.
- **API & Widget Integrations:** Displays real-time cluster metrics, storage utilization, download queues, and weather widgets powered by secure upstream API tokens.
- **GitLab Tile & Widget:** The [GitLab](gitlab.md) `HTTPRoute` annotations render the tile (weight `50`) with a GitLab widget showing issues, merges, projects, and events. The widget token and user ID (`HOMEPAGE_VAR_GITLAB_API_TOKEN` / `HOMEPAGE_VAR_GITLAB_USER_ID`) are synced from OpenBao `/cl01tl/gitlab/users/homepage-bot`. The legacy [Gitea](gitea.md) tile is disabled (`gethomepage.dev/enabled: "false"`).
- **Declarative ConfigMaps:** Global dashboard layout—including bookmarks, settings, widgets, and custom CSS styling—is managed via declarative ConfigMaps in GitOps.
- **Single-Replica Deployment:** Configured with `deploymentStrategy: Recreate` and single replica to prevent session and caching race conditions.
- **Routing & Connectivity:** Exposed via Traefik Gateway HTTPRoute on `home.alexlebens.dev` with synthetic availability monitoring via Prometheus Blackbox probes.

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

- **Version:** `v2.11.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/homepage)
- **App Sources:**
    - [github.com/gethomepage/homepage](https://github.com/gethomepage/homepage)
    - [github.com/gethomepage/homepage/pkgs/container/homepage](https://github.com/gethomepage/homepage/pkgs/container/homepage)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
