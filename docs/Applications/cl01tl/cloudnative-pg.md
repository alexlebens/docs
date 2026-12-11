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

- **Operator Model:** Installs the `cloudnative-pg` operator and the `plugin-barman-cloud` sidecar plugin as separate leader-elected controllers, each running 2 replicas spread across worker nodes (`topologySpreadConstraints` with `maxSkew: 1` and `DoNotSchedule`) and protected by a `minAvailable: 1` `PodDisruptionBudget`. The operator manages `Cluster` CRDs for lifecycle, failover, and rolling upgrades; the Barman Cloud plugin handles WAL archiving and physical base backups without requiring pg_basebackup wrappers. Operator concurrency is throttled (`maxConcurrentReconciles: 2`) with `ENABLE_INSTANCE_MANAGER_INPLACE_UPDATES: "true"` and `CLUSTERS_ROLLOUT_DELAY: "60"` set in `cnpg-controller-manager-config`, so operator upgrades do not trigger simultaneous pod restarts and cross-cluster rolling upgrades (such as `ClusterImageCatalog` minor updates) stagger 60 seconds apart.
- **Cluster Deployments & Image Catalogs:** Individual PostgreSQL clusters are provisioned via the custom [`postgres-cluster`](../../Helm%20Charts/postgres-cluster.md) (`v9.0.0+`) Helm chart (`<release>-postgres-cluster`). Cluster-wide operand images are centrally managed via the `postgresql-standard-trixie` `ClusterImageCatalog` (rendered by `templates/cluster-image-catalog.yaml` with digest-pinned PostgreSQL `major: 18`, `major: 19`, and `pgbouncer` `componentImages` entries), enabling declarative offline in-place major upgrades (`pg_upgrade --link`) with automatic `<cluster.name>-pg<major>-backup-<index>` Barman `serverName` isolation. Renovate guardrails keep `major: 18` and `major: 19` catalog entries tracked independently (`separateMultipleMajor: true`, regex `allowedVersions` per major slot, `automerge: false`) while disabling automated `major` bumps on PostgreSQL/PostGIS/VectorChord images and `postgres-cluster`.
- **Backup Topology:** Nightly base backups (`0 0 * * *`) write to a `postgres-backups` bucket on the local Garage S3 cluster (target `a`). Two additional replication jobs copy backups to a second local destination (bucket `c`) and to Backblaze B2 (bucket `postgres-backups-775957147abfbc73`, target `d`) for off-site durability.
- **Auto-Remediation:** Includes a scheduled self-healing CronJob (`*/10 * * * *`) with Bats regression coverage (`cnpg-remediate.bats`) that scans all CNPG clusters for failing standby instances with high restart counts ($\ge 5$) as well as `Running` standbys stuck in unrecoverable WAL/timeline divergence (detected via read-only `pods/log` inspection after `MIN_STANDBY_AGE_SECONDS: 600` with `MIN_DIVERGENCE_HITS: 3`). It enforces strict preflight and lifecycle guardrails: validating Kubernetes `/readyz` etcd quorum and control-plane health, never touching the primary, requiring a healthy primary (`$total > 0` ready containers), skipping operator-managed transitional phases (`Upgrading Postgres major version`, `Setting up primary`, `Creating a new replica`, `Upgrading cluster`, `Online upgrade in progress`, `Cluster upgrade delayed`, `Applying configuration`, `Switchover in progress`, `Failing over`, in-place primary restarts, `Promoting to primary cluster`, `Waiting for user action`, and `Cluster cannot proceed to reconciliation due to an error while interacting with plugins`), active `targetPGDataImageInfo` major upgrades, `cnpg.io/reconciliationLoop=disabled`, `cnpg.io/hibernation=on`, and `spec.nodeMaintenanceWindow.inProgress=true` without firing primary-missing alerts or deleting re-cloning replicas, enforcing a run throttle (`MAX_CLUSTERS: 2`) and 1-hour per-cluster cooldown, and ignoring terminating, low-restart startup (`Pending`, `ContainerCreating`, `PodInitializing`), image-pull (`ImagePullBackOff`, `ErrImagePull`), and self-recovered pods while still remediating genuine failing standbys (`CrashLoopBackOff`, `Error`, `OOMKilled`, unready with $\ge 5$ restarts, or `WALDiverged`) during `Cluster in healthy state` and `Waiting for the instances to become active`. It emits native Kubernetes `Warning`/`Normal` Events on the `Cluster`, dispatches **ntfy** alerts via OpenBao (`cnpg` topic), and deletes broken standby Pods and PVCs so the operator automatically reprovisions and re-synchronizes the replica.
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

- **Version:** `1.31.0`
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
