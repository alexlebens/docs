---
title: Cloudflare DDNS
description: >-
    A small, fast, and feature-rich dynamic DNS updater for Cloudflare with minimal dependencies.
icon: simple/cloudflare
---

<h1 align="center">Cloudflare DDNS</h1>

<figure markdown="span">
  ![Cloudflare DDNS](/images/logos/cloudflare.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A small, fast, and feature-rich dynamic DNS updater for Cloudflare.</figcaption>
</figure>

</br>

## Notes

Dynamic DNS updates the A record of the ddns.alexlebens.dev name to the public residential IP address of the homelab. This is useful for any direct connections that need to be made, such as Unifi's VPN service or Let's Encrypt certificates.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `20Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.17.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cloudflare-ddns)
- **App Sources:**
    - [github.com/favonia/cloudflare-ddns](https://github.com/favonia/cloudflare-ddns)
    - [hub.docker.com/r/favonia/cloudflare-ddns](https://hub.docker.com/r/favonia/cloudflare-ddns)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
