---
title: Gitea
description: >-
    Git with a cup of tea! Painless self-hosted all-in-one software development service, including Git hosting, code review, team collaboration, package registry and CI/CD
icon: simple/gitea
---

<h1 align="center">Gitea</h1>

<figure markdown="span">
  ![Gitea](/images/logos/gitea.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Git with a cup of tea! Painless self-hosted all-in-one software development service, including Git hosting, code review, team collaboration, package registry and CI/CD.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyetklktmo0d?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://gitea.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://gitea.alexlebens.dev" class="md-button md-button--app">Gitea</a>
</div>

</br>

!!! note "Tracking With Rybbit"

    This collects analytics and sent to Rybbit at [rybbit.alexlebens.dev](https://rybbit.alexlebens.dev/)

## Notes

Primary code repo, repositories set to replicate to a PiBox as well as GitHub for a layer of backup.

Runs Actions for workflows for testing, rendering, and releasing images/charts.

One of the more important applications running in cluster.

Recovery plan for disasters is complex since it stores data in PostgreSQL, S3 bucket, and on Ceph file system and preferably the recovery needs to be very consistent in point-in-time. Hopefully that never happens.

## Deployed Resources

| Component              | Details                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `1.1 cores` CPU / `2.1Gi` Memory                                                          |
| **Storage Requested**  | 57Gi Total &mdash; `7Gi` (ceph-block), `40Gi` (ceph-filesystem), `10Gi` (default)         |
| **Object Storage**     | Dedicated Garage S3 (`cluster-b.garage-b:3900`), Bucket: `gitea-assets`                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`gitea.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                  |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                         |

## Schedules & Backups

<<<<<<< HEAD
| Job Type          | Schedule       |
| ----------------- | -------------- |
| Gitea Tasks       | `0 20 5 * * *` |
| S3 Bucket Backups | `0 0 * * *`    |
| VolSync Backups   | `35 8 * * *`   |
=======
| Job Type           | Schedule       |
| ------------------ | -------------- |
| Gitea Tasks        | `0 20 5 * * *` |
| Gitea Tasks        | `0 0 * * *`    |
| VolSync Backups    | `35 8 * * *`   |
| S3 Offsite Backups | `0 0 * * *` (Tier A, Tier C, Tier D B2) |

>>>>>>> 417c247 (feat: update docs)

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `28.1.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/gitea)
- **App Sources:**
    - [github.com/go-gitea/gitea](https://github.com/go-gitea/gitea)
    - [github.com/renovatebot/renovate](https://github.com/renovatebot/renovate)
    - [github.com/TecharoHQ/anubis](https://github.com/TecharoHQ/anubis)
    - [gitea.com/gitea/gitea-mcp](https://gitea.com/gitea/gitea-mcp)
    - [hub.docker.com/r/gitea/gitea](https://hub.docker.com/r/gitea/gitea)
    - [hub.docker.com/r/gitea/runner](https://hub.docker.com/r/gitea/runner)
    - [hub.docker.com/_/docker](https://hub.docker.com/_/docker)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/techarohq/anubis/pkgs/container/anubis](https://github.com/techarohq/anubis/pkgs/container/anubis)
    - [hub.docker.com/r/gitea/gitea-mcp-server/tags](https://hub.docker.com/r/gitea/gitea-mcp-server/tags)
    - [gitea.com/gitea/helm-chart](https://gitea.com/gitea/helm-chart)
    - [gitea.com/gitea/helm-actions](https://gitea.com/gitea/helm-actions)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
