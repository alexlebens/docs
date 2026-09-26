---
title: Web Assets
description: >-
    Static asset hosting service for homelab services and personal websites, synchronized via Rclone to Garage S3 buckets.
icon: simple/rclone
---

<h1 align="center">Web Assets</h1>

<figure markdown="span">
  ![Web Assets](/images/logos/blog.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Static asset hosting service for homelab services and personal websites.</figcaption>
</figure>

</br>

## Notes

Web Assets serves static assets (such as logos, site favicons, backgrounds, and blog images) across homelab services (e.g., Homepage, Element Web, Gitea, Sparky Fitness, Postiz, and Docs) and personal websites.

### Architecture & Storage

- **Primary Cloud Storage**: Master assets are stored in a Backblaze B2 bucket (`web-assets-770aef58c931fcf4`).
- **Local S3 Hosting**: Assets are hosted on the local cluster using [Garage](./garage-operator.md) configured with static website hosting (`indexDocument: index.html`, `errorDocument: error.html`).
- **Gateway & Ingress**: Exposed at [web-assets.alexlebens.dev](https://web-assets.alexlebens.dev) via a Gateway API `HTTPRoute` mapped to Garage's S3 HTTP endpoint.

### Synchronization

Assets are automatically synchronized from Backblaze B2 using Rclone CronJobs:

- **Local Sync (`web-assets-local-rclone`)**: Syncs from Backblaze B2 to the local cluster Garage bucket every Friday at 06:00 UTC (`0 6 * * 5`).
- **Remote Sync (`web-assets-remote-rclone`)**: Syncs from Backblaze B2 to the remote Garage instance on [ps10rp](../../Hardware/Raspberry%20Pi/ps10rp.md) every Saturday at 06:00 UTC (`0 6 * * 6`).

Weekly execution schedules can also be reviewed in [Weekly Schedules](../../Infrastructure/Schedule/weekly.md).

## Deployed Resources

| Component         | Details                                                     |
| ----------------- | ----------------------------------------------------------- |
| **Connectivity**  | HTTPRoute via traefik-gateway (`web-assets.alexlebens.dev`) |
| **Observability** | Blackbox Probe, ServiceMonitor, Grafana Dashboard           |

## Schedules & Backups

| Job Type         | Schedule    |
| ---------------- | ----------- |
| Web-assets Tasks | `0 6 * * 5` |
| Web-assets Tasks | `0 6 * * 6` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.75.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/web-assets)
- **App Sources:**
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
