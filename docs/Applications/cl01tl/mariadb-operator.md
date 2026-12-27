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

The **MariaDB Operator** provides Kubernetes-native automation for managing highly available MariaDB and Galera database clusters, secondary replicas, users, grants, and database instances declaratively using Kubernetes CRDs.

Within the homelab, MariaDB Operator manages database backends for services requiring MySQL/MariaDB compatibility such as [Grimmory](./grimmory.md).

### Key Features

- **Declarative Database Lifecycle:** Deploys and manages MariaDB and Galera clusters via `MariaDB` custom resources, handling replica failovers, pod scheduling, and rolling updates.
- **Automated Certificate & Webhook Management:** Bundles dedicated `mariadb-operator-webhook` and `mariadb-operator-cert-controller` deployments for validating/mutating admission webhooks and automated TLS CA injection.
- **S3 Backup Storage:** Bundles the [`s3-bucket`](../../Helm%20Charts/s3-bucket.md) subchart to provision and replicate S3 storage (`mariadb-backups` bucket on Garage S3 target `a` and offsite target `d`) for logical and physical database backups.
- **Observability:** Exposes Prometheus metrics on port 8080 across the operator controller, admission webhook, and certificate controller, each monitored via dedicated `ServiceMonitor` resources.

## Deployed Resources

| Component              | Details                    |
| ---------------------- | -------------------------- |
| **Compute (Requests)** | `20m` CPU / `230Mi` Memory |
| **Observability**      | ServiceMonitor             |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `26.10.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/mariadb-operator)
- **App Sources:**
    - [github.com/mariadb-operator/mariadb-operator](https://github.com/mariadb-operator/mariadb-operator)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator-crds](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-operator-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
