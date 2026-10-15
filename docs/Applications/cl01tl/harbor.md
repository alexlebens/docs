---
title: Harbor
description: >-
    Harbor is an open source trusted cloud native registry project that stores, signs, and scans content.
icon: simple/harbor
---

<h1 align="center">Harbor</h1>

<figure markdown="span">
  ![Harbor](/images/logos/harbor.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source trusted cloud native registry project that stores, signs, and scans content.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoydl7ssm22of?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://harbor.alexlebens.dev" class="md-button md-button--app">Harbor</a>
</div>

</br>

## Notes

Pull through cache and registry for personal images built in Gitea.

[Talos](./talos) is configured to direct pulls to Docker, GitHub, and others to Harbor first. Stores these images as a cache to avoid rate limiting, primarily by Docker hub.

Any of my own images also get stored here to deploy.

Storage is saved in [Garage](./garage-b.md), which is NVME backed.

## Deployed Resources

| Component              | Details                                                 |
| ---------------------- | ------------------------------------------------------- |
| **Compute (Requests)** | `226m` CPU / `591Mi` Memory                             |
| **Storage Requested**  | 6Gi Total &mdash; `1Gi` (ceph-block), `5Gi` (default)   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`harbor.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                |
| **Authentication**     | Pocket ID (OIDC SSO)                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard       |

## Schedules & Backups

| Job Type     | Schedule       |
| ------------ | -------------- |
| Harbor Tasks | `0 25 5 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.15.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/harbor)
- **App Sources:**
    - [github.com/goharbor](https://github.com/goharbor)
    - [github.com/orgs/goharbor/packages](https://github.com/orgs/goharbor/packages)
    - [github.com/goharbor/harbor-helm](https://github.com/goharbor/harbor-helm)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
