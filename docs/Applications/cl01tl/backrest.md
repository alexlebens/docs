---
title: Backrest
description: >-
    Backrest is a web-accessible backup solution built on top of restic.
icon: material/cloud-upload
---

<h1 align="center">Backrest</h1>

<figure markdown="span">
  ![Backrest](/images/logos/backrest.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Backrest](/images/logos/backrest-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A web-accessible backup solution built on top of restic.</figcaption>
</figure>

<div align="center">
  <a href="https://backrest.alexlebens.dev" class="md-button md-button--app">Backrest</a>
</div>

</br>

## Notes

Must be manually configured in the app. Has been set up for targets at the remote - PiBox - or the Backblaze S3 buckets.

Mainly just for irreplaceable files.

For size constraint reasons, does not back up most video content.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `40Mi` Memory                                   |
| **Storage Requested**  | 13Gi Total &mdash; `11Gi` (ceph-block), `2Gi` (nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`backrest.alexlebens.dev`)  |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `55 7 * * *`  |
| VolSync Backups | `30 10 * * 5` |
| VolSync Backups | `30 9 * * 5`  |
| VolSync Backups | `50 7 * * *`  |
| VolSync Backups | `30 10 * * 4` |
| VolSync Backups | `30 9 * * 4`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.14.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/backrest)
- **App Sources:**
    - [github.com/garethgeorge/backrest](https://github.com/garethgeorge/backrest)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/garethgeorge/backrest/pkgs/container/backrest](https://github.com/garethgeorge/backrest/pkgs/container/backrest)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
