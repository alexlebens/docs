---
title: Kiwix
description: >-
    Kiwix is an open-source software that allows you to have the whole Wikipedia at your fingertips.
icon: simple/kiwix
---

<h1 align="center">Kiwix</h1>

<figure markdown="span">
  ![Kiwix](/images/logos/kiwix.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Kiwix](/images/logos/kiwix-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A open source software that allows you to have the whole Wikipedia at your fingertips.</figcaption>
</figure>

<div align="center">
  <a href="https://kiwix.alexlebens.dev" class="md-button md-button--app">Kiwix</a>
</div>

</br>

## Notes

Full collections, including images, of Wikipedia and other wiki type sites.

[qBittorrent](./qbittorrent/) has a category that will download the Kiwix files into the directory it reads from.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `1m` CPU / `10Mi` Memory                               |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (nfs-client)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`kiwix.alexlebens.dev`) |
| **Observability**      | Blackbox Probe                                         |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.8.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kiwix)
- **App Sources:**
    - [github.com/kiwix](https://github.com/kiwix)
    - [github.com/kiwix/kiwix-tools/pkgs/container/kiwix-serve](https://github.com/kiwix/kiwix-tools/pkgs/container/kiwix-serve)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
