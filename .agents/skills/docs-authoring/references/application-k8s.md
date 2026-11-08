# Kubernetes Application Page Template (`docs/Applications/cl01tl/<app>.md`)

Pages under `docs/docs/Applications/cl01tl/` document workloads deployed via Helm on the `cl01tl` Talos Kubernetes cluster.

## Automation Rules

- **Scaffold / Sync**: Run `mise run sync:docs <app>` to scaffold a new page from `.mise/lib/_template.md` or refresh managed sections (`<div align="center">` app buttons, `## Deployed Resources`, `## Guides`, `## Sources`).
- **Schedules**: Run `mise run sync:schedules` to refresh `## Schedules & Backups`.
- **Hand-Edited Sections**: Only edit frontmatter (`title`, `description`, `icon`), `<figure>`, Grafana button link, and `## Notes` (including `### Key Features` and architecture subsections).

## Reference Template

```markdown
---
title: <Application Display Name>
description: >-
    <One or two sentence summary of the service's purpose and functionality>
icon: <icon identifier, e.g. simple/<brand> or material/<icon>>
---

<h1 align="center"><Application Display Name></h1>

<figure markdown="span">
  ![<Application Display Name>](/images/logos/<app>.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![<Application Display Name>](/images/logos/<app>-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption><Brief caption describing service purpose></figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/<dashboard-uid>?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://<app>.alexlebens.dev" class="md-button md-button--app"><Application Display Name></a>
</div>

</br>

## Notes

<Overview of why the service is deployed, architectural notes, and role in the homelab.>

### Key Features

- **<Feature 1>:** <Details>
- **<Feature 2>:** <Details>
- **Authentication:** Protected behind Pocket ID (OIDC SSO) via OAuth2-Proxy sidecar / native OIDC.

### <Additional Subsections> _(Optional / As Appropriate)_

<!-- Add additional H3 subsections under Notes as appropriate for the workload, such as:
     - ### Architecture & Storage Topology
     - ### Configuration & Environment
     - ### Database Migrations & Clustering
     - ### Custom Extensions & Init Scripts
     - ### Integration Notes -->

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `<cpu>` CPU / `<memory>` Memory                           |
| **Storage Requested**  | `<size>` Total &mdash; `<size>` (ceph-block / nfs-client) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`<app>.alexlebens.dev`)    |
| **Database / Cache**   | CloudNativePG (PostgreSQL) / Valkey Cache                 |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                        |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard         |

## Schedules & Backups

| Job Type        | Schedule     |
| --------------- | ------------ |
| VolSync Backups | `0 11 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [<Guide Title>](../../Guides/<Folder>/<guide>.md)

## Sources

- **Version:** `<pinned-image-tag>`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/<app>)
- **App Sources:**
    - [github.com/<upstream>/<repo>](https://github.com/<upstream>/<repo>)
    - [hub.docker.com/r/<repo>](https://hub.docker.com/r/<repo>)
```
