---
title: Home Assistant
description: >-
    Open source home automation that puts local control and privacy first. Powered by a worldwide community of tinkerers and DIY enthusiasts.
icon: material/home-assistant
---

<h1 align="center">Home Assistant</h1>

<figure markdown="span">
  ![Home Assistant](/images/logos/home-assistant.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open source home automation that puts local control and privacy first. Powered by a worldwide community of tinkerers and DIY enthusiasts.</figcaption>
</figure>

<div align="center">
  <a href="https://home-assistant.alexlebens.dev" class="md-button md-button--app">Home Assistant</a>
</div>

</br>

## Notes

Home automation, connecting to various IoT devices through Zigbee, Matter, etc.

Currently unused.

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `400Mi` Memory                                       |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                            |
| **Connectivity**       | HTTPRoute via traefik-gateway (`home-assistant.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                            |
| **Observability**      | Blackbox Probe, ServiceMonitor                                  |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `40 10 * * 1` |
| VolSync Backups | `40 9 * * 1`  |
| VolSync Backups | `45 8 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2026.10.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/home-assistant)
- **App Sources:**
    - [github.com/home-assistant/core](https://github.com/home-assistant/core)
    - [github.com/home-assistant/core/pkgs/container/home-assistant](https://github.com/home-assistant/core/pkgs/container/home-assistant)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
