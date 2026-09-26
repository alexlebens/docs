---
title: MariaDB Operator
description: >-
    Run and operate MariaDB in a cloud native way. Declaratively manage your MariaDB using Kubernetes CRDs rather than imperative commands.
icon: simple/mariadb
---

<h1 align="center">MariaDB Operator</h1>

<figure markdown="span">
  ![MariaDB Operator](/images/logos/mariadb.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Run and operate MariaDB in a cloud native way. Declaratively manage your MariaDB using Kubernetes CRDs rather than imperative commands.</figcaption>
</figure>

</br>

## Notes

Very durable, survives and heals from several node outages.

Only really used for [Grimmory](./grimmory) though.

## Deployed Resources

| Component         | Details        |
| ----------------- | -------------- |
| **Observability** | ServiceMonitor |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `26.10.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/mariadb-operator)
- **App Sources:**
    - [github.com/mariadb-operator/mariadb-operator](https://github.com/mariadb-operator/mariadb-operator)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator-crds](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
