---
title: MediaLyze
description: >-
    Self-hosted media library analysis for large video collections.
icon: material/multimedia
---

<h1 align="center">MediaLyze</h1>

<figure markdown="span">
  ![MediaLyze](/images/logos/medialyze.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![MediaLyze](/images/logos/medialyze-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Self-hosted media library analysis for large video collections.</figcaption>
</figure>

<div align="center">
  <a href="https://medialyze.alexlebens.dev" class="md-button md-button--app">Medialyze</a>
</div>

</br>

## Notes

Collects and presents metadata on all media, shows graphs and such.

Kind of neat to see the stats, but haven't found much purpose outside of curiosity.

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `100Mi` Memory                                  |
| **Storage Requested**  | 2Gi Total &mdash; `1Gi` (ceph-block), `1Gi` (nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`medialyze.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `50 10 * * 0` |
| VolSync Backups | `50 9 * * *`  |
| VolSync Backups | `50 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.19.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/medialyze)
- **App Sources:**
    - [github.com/frederikemmer/MediaLyze](https://github.com/frederikemmer/MediaLyze)
    - [github.com/frederikemmer/MediaLyze/pkgs/container/medialyze](https://github.com/frederikemmer/MediaLyze/pkgs/container/medialyze)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
