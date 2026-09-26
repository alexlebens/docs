---
title: Plex
description: >-
    Plex organizes video, music and photos from personal media libraries and streams them to smart TVs, streaming boxes and mobile devices.
icon: simple/plex
---

<h1 align="center">Plex</h1>

<figure markdown="span">
  ![Plex](/images/logos/plex.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Organizes video, music and photos from personal media libraries and streams them to smart TVs, streaming boxes and mobile devices.</figcaption>
</figure>

<div align="center">
  <a href="https://plex.alexlebens.dev" class="md-button md-button--app">Plex</a>
</div>

</br>

## Notes

Very easy to use, so kept running in case of sharing to others.

Primarily migrated over to [Jellyfin](./jellyfin).

## Deployed Resources

| Component              | Details                                                      |
| ---------------------- | ------------------------------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `100Mi` Memory                                   |
| **GPU / Acceleration** | intel/i915: 1                                                |
| **Storage Requested**  | 201Gi Total &mdash; `200Gi` (ceph-block), `1Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`plex.alexlebens.dev`)        |
| **Observability**      | Blackbox Probe                                               |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.43.4.10903-e5521bd8c-ls325`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/plex)
- **App Sources:**
    - [www.plex.tv/](https://www.plex.tv/)
    - [github.com/linuxserver/docker-plex](https://github.com/linuxserver/docker-plex)
    - [github.com/linuxserver/docker-plex/pkgs/container/plex](https://github.com/linuxserver/docker-plex/pkgs/container/plex)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
