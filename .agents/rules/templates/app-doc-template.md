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

### <Additional Subsections> *(Optional / As Appropriate)*
<!-- Add additional H3 subsections under Notes as appropriate for the workload, such as:
     - ### Architecture & Storage Topology
     - ### Configuration & Environment
     - ### Database Migrations & Clustering
     - ### Custom Extensions & Init Scripts
     - ### Integration Notes -->

## Deployed Resources

| Component              | Details                                                    |
| ---------------------- | ---------------------------------------------------------- |
| **Compute (Requests)** | `<cpu>` CPU / `<memory>` Memory                            |
| **Storage Requested**  | `<size>` Total &mdash; `<size>` (ceph-block / nfs-client)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`<app>.alexlebens.dev`)     |
| **Database / Cache**   | CloudNativePG (PostgreSQL) / Dragonfly / Redis             |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                         |
| **Observability**      | Blackbox Probe, ServiceMonitor                             |

## Schedules & Backups

| Job Type        | Schedule       |
| --------------- | -------------- |
| VolSync Backups | `0 11 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

*(Note: The table above is automatically managed and updated by docs/scripts/sync_schedules.py. Run the script rather than editing by hand).*

## Sources

- **Version:** `<pinned-image-tag>`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/<app>)
- **App Sources:**
    - [github.com/<upstream>/<repo>](https://github.com/<upstream>/<repo>)
    - [hub.docker.com/r/<repo>](https://hub.docker.com/r/<repo>)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/<chart>](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/<chart>)
