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

Keeps the `ddns.alexlebens.dev` A record continuously in sync with the homelab's public residential IP address. Moved from `cl01tl` to `cl02tl` so dynamic DNS updates stay online during `cl01tl` maintenance. This is essential for external services that need a stable hostname to reach the homelab directly, such as Unifi's VPN service and Let's Encrypt ACME DNS-01 challenge verification.

### Key Features

- **IPv4-Only Updates:** Only resolves and publishes an IPv4 address (`IP6_PROVIDER: none`), matching the homelab's single-stack public connectivity.
- **Cloudflare API Integration:** Authenticates against the Cloudflare API using a scoped API token synced from [OpenBao](../cl01tl/openbao.md) (`/cl02tl/cloudflare-ddns`) via an `ExternalSecret`, updating the DNS A record for `ddns.alexlebens.dev`.
- **Shoutrrr Notifications:** On each IP change event, a push notification is sent via [Ntfy](../cl01tl/ntfy.md) over `https://ntfy.alexlebens.dev` using a Shoutrrr URL assembled dynamically from credentials stored in OpenBao (`/cl02tl/ntfy/users/cl02tl`, `/cl02tl/ntfy/topics`).
- **Minimal Footprint:** Runs as a single non-root `Recreate` deployment with a read-only root filesystem and all capabilities dropped, consuming under `10Mi` of memory.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `1.18.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/cloudflare-ddns)
- **App Sources:**
    - [github.com/favonia/cloudflare-ddns](https://github.com/favonia/cloudflare-ddns)
    - [hub.docker.com/r/favonia/cloudflare-ddns](https://hub.docker.com/r/favonia/cloudflare-ddns)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
