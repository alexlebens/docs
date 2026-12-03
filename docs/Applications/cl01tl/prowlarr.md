---
title: Prowlarr
description: >-
    Prowlarr is an indexer manager/proxy built on the popular *arr .net/reactjs base stack to integrate with your various PVR apps, supporting management of both Torrent Trackers and Usenet Indexers.
icon: material/transit-connection-variant
---

<h1 align="center">Prowlarr</h1>

<figure markdown="span">
  ![Prowlarr](/images/logos/prowlarr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An indexer manager/proxy built on the popular *arr .net/reactjs base stack to integrate with your various PVR apps, supporting management of both Torrent Trackers and Usenet Indexers.</figcaption>
</figure>

<div align="center">
  <a href="https://prowlarr.alexlebens.dev" class="md-button md-button--app">Prowlarr</a>
</div>

</br>

## Notes

Prowlarr serves as the centralized indexer management proxy for the homelab's media stack. It aggregates and manages both Usenet indexers and Torrent trackers, automatically synchronizing indexer settings, credentials, and search capabilities across client Servarr applications ([Radarr](./radarr/), [Sonarr](./sonarr/), [Lidarr](./lidarr/), and [Readarr](./grimmory/)).

### Key Features

- **Centralized Indexer Sync**: Configures torrent and Usenet indexers in a single location and automatically synchronizes them via API to downstream apps like [Radarr](./radarr/), [Sonarr](./sonarr/), and [Lidarr](./lidarr/).
- **Indexer Proxy & Management**: Proxies indexer requests with support for custom search capabilities, category mappings, and rate limiting to avoid indexer bans.
- **Authentication & Access Control**: Secured with an `oauth2-proxy` sidecar integrated with [Pocket ID](./pocket-id-operator/) (OIDC SSO), restricting dashboard access to members of the `admin` group.
- **Storage & State**: Application configuration, indexer profiles, and SQLite state reside on a 5Gi `ceph-block` persistent volume mounted at `/config`.
- **Automated Backup Tiering**: SQLite database and configuration files are protected using [VolSync](./volsync.md) with automated snapshots across Tier A (daily local), Tier C (weekly NAS), and Tier D (weekly Backblaze B2).
- **Observability & Health Checks**: Exposes Prometheus metrics via an [exportarr](https://github.com/onedr0p/exportarr) sidecar on port 9792 and OAuth proxy metrics on port 44180 via a `ServiceMonitor`, paired with multi-target synthetic Blackbox probes and the `Prowlarr` Grafana dashboard (`applications` folder).

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `27m` CPU / `230Mi` Memory                                |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`prowlarr.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                        |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard         |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `45 10 * * *` |
| VolSync Backups | `55 10 * * 4` |
| VolSync Backups | `55 9 * * 4`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.1.0.5799-ls171`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/prowlarr)
- **App Sources:**
    - [github.com/Prowlarr/Prowlarr](https://github.com/Prowlarr/Prowlarr)
    - [github.com/linuxserver/docker-prowlarr](https://github.com/linuxserver/docker-prowlarr)
    - [github.com/onedr0p/exportarr](https://github.com/onedr0p/exportarr)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/linuxserver/docker-prowlarr/pkgs/container/prowlarr](https://github.com/linuxserver/docker-prowlarr/pkgs/container/prowlarr)
    - [github.com/onedr0p/exportarr/pkgs/container/exportarr](https://github.com/onedr0p/exportarr/pkgs/container/exportarr)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
