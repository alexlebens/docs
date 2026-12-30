---
title: Komodo
description: >-
    Komodo is a tool to build and deploy software across many servers.
icon: simple/docker
---

<h1 align="center">Komodo</h1>

<figure markdown="span">
  ![Komodo](/images/logos/komodo.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Komodo](/images/logos/komodo-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A tool to build and deploy software across many servers.</figcaption>
</figure>

<div align="center">
  <a href="https://komodo.alexlebens.dev" class="md-button md-button--app">Komodo</a>
</div>

</br>

## Notes

Manages deployments of single nodes hosts with docker compose stacks.

Manual setup, but follows Git ops with webhook triggered updates from [GitLab](gitlab.md).

Compose files are placed in [infrastructure](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/hosts) under the hosts dir.

Strongly considering removing this. It requires MongoDB, but currently passed through a shim called FerretDB is use PostgreSQL. Very heavy for what I need. Would replace with podman and cron on each host instead.

### Key Features

- **Docker Compose Management:** Builds and deploys compose stacks across edge servers with automatic updates.
- **GitOps Webhooks:** Automates deployments triggered via GitLab push webhooks.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) native integration.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `570m` CPU / `1.3Gi` Memory                                    |
| **Storage Requested**  | 21Gi Total &mdash; `11Gi` (ceph-block), `10Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`komodo.alexlebens.dev`)        |
| **Database / Cache**   | Percona MongoDB                                                |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type          | Schedule      |
| ----------------- | ------------- |
| S3 Bucket Backups | `0 0 * * *`   |
| VolSync Backups   | `20 9 * * *`  |
| VolSync Backups   | `45 10 * * 1` |
| VolSync Backups   | `45 9 * * 1`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [Update Komodo Hosts](../../Guides/Komodo/update-hosts.md)

## Sources

- **Version:** `2.4.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/komodo)
- **App Sources:**
    - [github.com/moghtech/komodo](https://github.com/moghtech/komodo)
    - [github.com/moghtech/komodo/pkgs/container/komodo-core](https://github.com/moghtech/komodo/pkgs/container/komodo-core)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db](https://github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
