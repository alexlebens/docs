---
title: Audiobookshelf
description: >-
    Audiobookshelf is a self-hosted audiobook and podcast server.
icon: simple/audiobookshelf
---

<h1 align="center">Audiobookshelf</h1>

<figure markdown="span">
  ![Audiobookshelf](../images/logos/audiobookshelf.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted audiobook, podcast, and book server.</figcaption>
</figure>

<div align="center">
  <a href="https://audiobookshelf.alexlebens.dev" class="md-button md-button--app">Audiobookshelf</a>
</div>

</br>

## Notes

Mostly for podcast archiving and listening to audiobooks.

Backup for [Grimmory](./grimmory/) for books, but not primary.

Kind of difficult to manage podcasts though, and the phone apps don't auto download to the phone. But works as a very effective archive.

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `11m` CPU / `220Mi` Memory                                      |
| **Storage Requested**  | 15.5Gi Total &mdash; `12.5Gi` (ceph-block), `3Gi` (nfs-client)  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`audiobookshelf.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                            |
| **Observability**      | Blackbox Probe, ServiceMonitor                                  |

## Schedules & Backups

| Job Type             | Schedule      |
| -------------------- | ------------- |
| Audiobookshelf Tasks | `0 0 1 1 *`   |
| VolSync Backups      | `35 7 * * *`  |
| VolSync Backups      | `30 10 * * 1` |
| VolSync Backups      | `30 9 * * 1`  |
| VolSync Backups      | `45 7 * * *`  |
| VolSync Backups      | `30 10 * * 3` |
| VolSync Backups      | `30 9 * * 3`  |
| VolSync Backups      | `40 7 * * *`  |
| VolSync Backups      | `30 10 * * 2` |
| VolSync Backups      | `30 9 * * 2`  |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `2.36.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/audiobookshelf)
- **App Sources:**
    - [github.com/advplyr/audiobookshelf](https://github.com/advplyr/audiobookshelf)
    - [github.com/rmcrackan/Libation](https://github.com/rmcrackan/Libation)
    - [github.com/caronc/apprise](https://github.com/caronc/apprise)
    - [github.com/advplyr/audiobookshelf/pkgs/container/audiobookshelf](https://github.com/advplyr/audiobookshelf/pkgs/container/audiobookshelf)
    - [github.com/caronc/apprise-api/pkgs/container/apprise](https://github.com/caronc/apprise-api/pkgs/container/apprise)
    - [hub.docker.com/r/rmcrackan/libation](https://hub.docker.com/r/rmcrackan/libation)
    - [hub.docker.com/_/ubuntu/tags](https://hub.docker.com/_/ubuntu/tags)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
