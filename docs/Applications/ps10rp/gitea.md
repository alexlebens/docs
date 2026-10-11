---
title: Gitea
description: Standalone edge Git service with PostgreSQL on ps10rp
icon: simple/gitea
---

<h1 align="center">Gitea</h1>

<figure markdown="span">
  ![Gitea](/images/logos/gitea.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Gitea instance running on ps10rp.</figcaption>
</figure>

</br>

## Notes

Gitea is a painless self-hosted Git service. On `ps10rp`, it provides an isolated, resilient Git infrastructure running independently of the main Kubernetes cluster.

Accessible through Traefik ingress at `gitea.lebens-home.net` and through Tailscale at `gitea-ps10rp`.

## Service Configuration

- **Host**: `ps10rp`
- **Compose Location**: `infrastructure/hosts/ps10rp/gitea`
- **Containers**:
    - `gitea`:
        - **Image**: `gitea/gitea:1.27.3`
        - **Port**: `3000` (routed via Traefik ingress)
        - **Database**: PostgreSQL on internal isolated network `db-isolated`
        - **Hostname**: `gitea.lebens-home.net`
    - `postgresql`:
        - **Image**: `postgres:18.1-alpine3.21`
        - **Database**: `gitea`
    - `tailscale-gitea`:
        - **Image**: `ghcr.io/tailscale/tailscale:v1.102.5`
        - **Hostname**: `gitea-ps10rp`

## Schedules & Backups

| Job Type          | Schedule      |
| ----------------- | ------------- |
| Gitea Tasks       | `0 0 0 * * *` |
| S3 Bucket Backups | `0 0 * * *`   |
| S3 Bucket Backups | `0 0 * * 0`   |
| VolSync Backups   | `0 0 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `gitea/gitea`
- **Upstream Repository**: [go-gitea/gitea](https://github.com/go-gitea/gitea)
