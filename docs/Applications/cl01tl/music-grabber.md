---
title: Music Grabber
description: >-
    A self-hosted music acquisition service. Search YouTube, SoundCloud, Soulseek, MP3Phoenix and Monochrome (Tidal lossless), tap a result and it downloads the best quality audio straight into your music library.
icon: material/music-box-multiple
---

<h1 align="center">Music Grabber</h1>

<figure markdown="span">
  ![Music Grabber](/images/logos/music-grabber.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted music acquisition service. Search YouTube, SoundCloud, Soulseek, MP3Phoenix and Monochrome (Tidal lossless), tap a result and it downloads the best quality audio straight into your music library.</figcaption>
</figure>

<div align="center">
  <a href="https://music-grabber.alexlebens.dev" class="md-button md-button--app">Music Grabber</a>
</div>

</br>

## Notes

An alternative to [yubal](./yubal), it collects music as directed.

Unused currently.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `50Mi` Memory                                      |
| **Storage Requested**  | 2Gi Total &mdash; `1Gi` (ceph-block), `1Gi` (nfs-client)       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`music-grabber.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                             |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `55 9 * * *`  |
| VolSync Backups | `50 10 * * 1` |
| VolSync Backups | `50 9 * * 1`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.2.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/music-grabber)
- **App Sources:**
    - [gitlab.com/g33kphr33k/musicgrabber](https://gitlab.com/g33kphr33k/musicgrabber)
    - [hub.docker.com/r/g33kphr33k/musicgrabber](https://hub.docker.com/r/g33kphr33k/musicgrabber)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
