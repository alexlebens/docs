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

The foundation for all PostgreSQL workloads in the cluster. Many core services depend on CNPG-managed databases, making it critical infrastructure on par with the CNI and storage layers.

### Key Features

- **Operator Model:** Installs the `cloudnative-pg` operator and the `plugin-barman-cloud` sidecar plugin as separate controllers. The operator manages `Cluster` CRDs for lifecycle, failover, and rolling upgrades; the Barman Cloud plugin handles WAL archiving and physical base backups without requiring pg_basebackup wrappers. Operator concurrency is throttled (`maxConcurrentReconciles: 2`) with `ENABLE_INSTANCE_MANAGER_INPLACE_UPDATES: "true"` enabled in `cnpg-controller-manager-config` so operator upgrades do not trigger simultaneous pod restarts across all PostgreSQL clusters.
- **Cluster Deployments:** Individual PostgreSQL clusters are provisioned via the custom [postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster) Helm chart, which wraps CNPG `Cluster` CRDs with sane defaults and consistent configuration.
- **Backup Topology:** Nightly base backups (`0 0 * * *`) write to a `postgres-backups` bucket on the local Garage S3 cluster (target `a`). Two additional replication jobs copy backups to a second local destination (bucket `c`) and to Backblaze B2 (bucket `postgres-backups-775957147abfbc73`, target `d`) for off-site durability.
- **Auto-Remediation:** Includes a scheduled self-healing CronJob (`*/10 * * * *`) that scans all CNPG clusters for failing/corrupted standby instances with high restart counts ($\ge 5$). It enforces strict safety guardrails: preflight validation of Kubernetes `/readyz` etcd quorum and control-plane health, never touching the primary, requiring healthy primary status, a configurable run throttle (`MAX_CLUSTERS`, set to 2 per run), and enforcing a 1-hour cooldown per cluster. It emits native Kubernetes `Warning`/`Normal` Events on the `Cluster` resource, dispatches high-priority **ntfy** alerts via OpenBao (`cnpg` topic) for non-routine conditions (primary unhealthy, etcd quorum loss, persistent failure during cooldown, and flapping), and wipes broken standby Pods and PVCs so the operator automatically reprovisions and re-synchronizes the replica.
- **Observability:** Exposes per-cluster metrics via `PodMonitor` scraped by Prometheus, with a dedicated Grafana dashboard covering replication lag, WAL activity, and connection counts.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `15m` CPU / `200Mi` Memory        |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `*/10 * * * *` |
| Postgres Backups | `0 2 * * 1`    |
| Postgres Backups | `30 2 * * 1`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.30.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cloudnative-pg)
- **App Sources:**
    - [github.com/cloudnative-pg/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg)
    - [github.com/cloudnative-pg/plugin-barman-cloud](https://github.com/cloudnative-pg/plugin-barman-cloud)
    - [github.com/cloudnative-pg/cloudnative-pg/pkgs/container/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg/pkgs/container/cloudnative-pg)
    - [github.com/cloudnative-pg/plugin-barman-cloud/pkgs/container/plugin-barman-cloud](https://github.com/cloudnative-pg/plugin-barman-cloud/pkgs/container/plugin-barman-cloud)
    - [github.com/cloudnative-pg/postgres-containers/pkgs/container/postgresql](https://github.com/cloudnative-pg/postgres-containers/pkgs/container/postgresql)
    - [github.com/cloudnative-pg/charts/tree/main/charts/cloudnative-pg](https://github.com/cloudnative-pg/charts/tree/main/charts/cloudnative-pg)
    - [github.com/cloudnative-pg/charts/tree/main/charts/plugin-barman-cloud](https://github.com/cloudnative-pg/charts/tree/main/charts/plugin-barman-cloud)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
