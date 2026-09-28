---
title: Seerr
description: >-
    Open-source media request and discovery manager for Jellyfin, Plex, and Emby.
icon: material/image-search-outline
---

<h1 align="center">Seerr</h1>

<figure markdown="span">
  ![Seerr](/images/logos/seerr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open-source media request and discovery manager for Jellyfin, Plex, and Emby.</figcaption>
</figure>

<div align="center">
  <a href="https://seerr.alexlebens.dev" class="md-button md-button--app">Seerr</a>
</div>

</br>

## Notes

Recently updated as a merger from Overseer and Jellyseer. Manages requests of media to make them available in Jellyfin.

Pending integration of [Lidarr](./lidarr/), currently just for the [Radarr](./radarr/) and [Sonarr](./sonarr/) services.

Credentials are from [Jellyfin](./jellyfin/).

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `50m` CPU / `550Mi` Memory                             |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`seerr.alexlebens.dev`) |
| **Observability**      | Blackbox Probe                                         |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 11 * * *` |
| VolSync Backups | `0 11 * * 6`  |
| VolSync Backups | `0 10 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/seerr)
- **App Sources:**
    - [github.com/seerr-team/seerr](https://github.com/seerr-team/seerr)
    - [github.com/seerr-team/seerr/pkgs/container/seerr](https://github.com/seerr-team/seerr/pkgs/container/seerr)
    - [github.com/seerr-team/seerr/tree/develop/charts/seerr-chart](https://github.com/seerr-team/seerr/tree/develop/charts/seerr-chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
