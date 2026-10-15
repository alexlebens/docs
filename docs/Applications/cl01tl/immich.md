---
title: Immich
description: >-
    High performance self-hosted photo and video management solution.
icon: simple/immich
---

<h1 align="center">Immich</h1>

<figure markdown="span">
  ![Immich](/images/logos/immich.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>High performance self-hosted photo and video management solution.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyewmhz2by8b?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://immich.alexlebens.dev" class="md-button md-button--app">Immich</a>
</div>

</br>

## Notes

Photos are stored internally, though a full copy is also kept on the NAS. Publicly available if I ever want to share links. Generally I keep the photos here somewhat curated from the raw that is saved in Google Photos.

## Deployed Resources

| Component              | Details                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `42m` CPU / `1.0Gi` Memory                                                                 |
| **GPU / Acceleration** | intel/i915: 1                                                                              |
| **Storage Requested**  | 112Gi Total &mdash; `112Gi` (ceph-block)                                                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`immich.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                          |

## Schedules & Backups

| Job Type        | Schedule       |
| --------------- | -------------- |
| Immich Tasks    | `0 35 5 * * *` |
| VolSync Backups | `40 10 * * 3`  |
| VolSync Backups | `40 9 * * 3`   |
| VolSync Backups | `55 8 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.3.3`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/immich)
- **App Sources:**
    - [github.com/immich-app/immich](https://github.com/immich-app/immich)
    - [github.com/ismaildakrory/immich-memories-notify](https://github.com/ismaildakrory/immich-memories-notify)
    - [github.com/immich-app/immich/pkgs/container/immich-server](https://github.com/immich-app/immich/pkgs/container/immich-server)
    - [github.com/orgs/immich-app/packages/container/package/immich-machine-learning](https://github.com/orgs/immich-app/packages/container/package/immich-machine-learning)
    - [github.com/ismaildakrory/immich-memories-notify/pkgs/container/immich-memories-notify](https://github.com/ismaildakrory/immich-memories-notify/pkgs/container/immich-memories-notify)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
