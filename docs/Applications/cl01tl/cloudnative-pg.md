---
title: CloudNativePG
description: >-
    CloudNativePG (CNPG) is an open-source platform designed to seamlessly manage PostgreSQL databases in Kubernetes environments.
icon: simple/postgresql
---

<h1 align="center">CloudNativePG</h1>

<figure markdown="span">
  ![CloudNativePG](/images/logos/cloudnative.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![CloudNativePG](/images/logos/cloudnative-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open-source platform designed to seamlessly manage PostgreSQL databases in Kubernetes environments.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyc4xrqm03ke?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

A very important application since many core services and applications depend on PostgreSQL databases.

Backups to the NAS with replication of the base backups to remote and Backblaze S3 endpoints.

Used in conjunction with [this](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster) Helm Chart to easily deploy and manage the application PostgreSQL instances.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `6m` CPU / `130Mi` Memory         |
| **Observability**      | PodMonitor, Grafana Dashboard     |

## Schedules & Backups

| Job Type         | Schedule    |
| ---------------- | ----------- |
| Postgres Backups | `0 0 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.30.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cloudnative-pg)
- **App Sources:**
    - [github.com/cloudnative-pg/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg)
    - [github.com/cloudnative-pg/plugin-barman-cloud](https://github.com/cloudnative-pg/plugin-barman-cloud)
    - [github.com/cloudnative-pg/cloudnative-pg/pkgs/container/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg/pkgs/container/cloudnative-pg)
    - [github.com/cloudnative-pg/plugin-barman-cloud/pkgs/container/plugin-barman-cloud](https://github.com/cloudnative-pg/plugin-barman-cloud/pkgs/container/plugin-barman-cloud)
    - [github.com/cloudnative-pg/postgres-containers/pkgs/container/postgresql](https://github.com/cloudnative-pg/postgres-containers/pkgs/container/postgresql)
    - [github.com/cloudnative-pg/charts/tree/main/charts/cloudnative-pg](https://github.com/cloudnative-pg/charts/tree/main/charts/cloudnative-pg)
    - [github.com/cloudnative-pg/charts/tree/main/charts/plugin-barman-cloud](https://github.com/cloudnative-pg/charts/tree/main/charts/plugin-barman-cloud)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
