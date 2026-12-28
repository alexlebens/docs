---
title: postgres-cluster
description: Enterprise-grade PostgreSQL clusters powered by CloudNativePG with ClusterImageCatalog support, automated S3 backups, in-place major upgrades, and PgBouncer pooling.
icon: simple/postgresql
---

<h1 align="center">postgres-cluster</h1>

<figure markdown="span">
  ![CloudNativePG Logo](/images/logos/cloudnative-pg.webp#only-light){ width="200" loading=lazy .no-image-shadow }
  ![CloudNativePG Logo](/images/logos/cloudnative-pg-dark.webp#only-dark){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Enterprise-grade PostgreSQL cluster management on Kubernetes using CloudNativePG.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster" class="md-button md-button--primary">Chart Source</a>
  <a href="https://cloudnative-pg.io/" class="md-button">CloudNativePG Project</a>
  <a href="../Applications/cl01tl/cloudnative-pg.md" class="md-button">CNPG Operator Doc</a>
</div>

</br>

## Overview

The `postgres-cluster` chart (`v10.1.0`, targeting CloudNativePG `v1.31.0`) is a high-level wrapper chart designed to deploy production-ready, highly available PostgreSQL clusters using the [CloudNativePG (CNPG)](https://cloudnative-pg.io/) operator.

Deploying a stateful database in Kubernetes requires addressing backups, continuous write-ahead log (WAL) archiving, automated failover, connection pooling, credential lifecycle management, and major version upgrades. This chart packages all of these concerns into a unified, GitOps-friendly interface:

- **Versionless Naming & In-Place Major Upgrades:** Defaults `Cluster` resources to `<release>-postgres-cluster` without embedding the PostgreSQL major version in Kubernetes resource, Service, or Secret names. Future major version bumps (e.g. changing `cluster.imageCatalogRef.major`) trigger declarative CNPG in-place `pg_upgrade` cleanly without breaking dependent application manifests.
- **Centralized Image Catalogs (`ClusterImageCatalog` / `ImageCatalog`):** Defaults to a shared `ClusterImageCatalog` (`postgresql-standard-trixie`, `major: 19`), supports an optional chart-managed namespaced `ImageCatalog` (`imageCatalog.create: true`), and preserves direct `cluster.image` overrides (e.g. PostGIS, VectorChord) with automatic precedence.
- **High Availability, Security & Lifecycle Hardening:** Deploys a 3-node topology with streaming replication, pod anti-affinity, `topologySpreadConstraints`, `PodDisruptionBudget`, `nodeMaintenanceWindow`, configurable startup/shutdown/switchover/failover timers (accepting explicit `0`), custom probes, `seccompProfile: RuntimeDefault`, pod/container `securityContext` overrides, `serviceAccountName`/`serviceAccountTemplate`, `replicationSlots`, inline `cluster.roles` (`spec.managed.roles`), and optional `resizeInUseVolumes`.
- **Automated S3 Backups, Major-Scoped `serverName` Rotation & Sidecar Config:** Integrates with [Barman Cloud](https://cloudnative-pg.io/plugin-barman-cloud/docs/) to stream WALs to S3-compatible object storage with automatic major-version isolation (`<cluster.name>-pg<major>-backup-<index>`), configurable `instanceSidecarConfiguration` (defaulting `AWS_REQUEST_CHECKSUM_CALCULATION` and `AWS_RESPONSE_CHECKSUM_VALIDATION` to `when_required` for non-AWS S3 compatibility), and `ScheduledBackup` defaulting to `target: prefer-standby` to offload backup IOPS from the primary.
- **Disaster Recovery, PITR & Logical Import:** Supports `mode: recovery` with `objectStore` (including `clusterName` and `serverNameOverride` for cross-cluster or legacy-named restores), `backup`, and logical `import` (`microservice` or `monolith`).
- **Declarative Databases, Roles & OCI `ImageVolume` Extensions:** Manages `Database` and `DatabaseRole` CRDs (`databases`, `roles`), CNPG 1.30 OCI `ImageVolume` extensions (`cluster.postgresql.extensions`), and PostgreSQL auth/engine config (`pg_hba`, `pg_ident`, `ldap`, `promotionTimeout`, `enableAlterSystem`, `synchronous`).
- **PgBouncer Connection Pooling:** Deploys CNPG `Pooler` resources with `imageCatalogRef` or direct `image` (mutually exclusive), `deploymentStrategy`, `serviceAccountName`, `serviceTemplate`, `paused`, and `PodMonitor` metrics.
- **Comprehensive Monitoring & Version Tracking:** Bundles `PodMonitor` resources and synced upstream + custom `PrometheusRule` alerts (`cnpg.io/cluster` label, `namespaceOverride` propagation, `additionalLabels`, clean Prometheus Go template rendering, `excludeRules: []` with `CNPGClusterLastFailedArchiveTimeWarning` tuned to `> 0` and `for: 15m`), and automatically populates `spec.inheritedMetadata.annotations` (`match-regex.version-checker.io/postgres`) across direct image tags, chart-managed `ImageCatalog` entries, and standard `ClusterImageCatalog` names while allowing overrides via `cluster.inheritedMetadata`.

---

## Cluster Topology

```
                     ┌──────────────────────────────────────┐
                     │    ClusterImageCatalog / ImageCatalog │
                     │  (e.g. postgresql-standard-trixie)    │
                     └──────────────────┬───────────────────┘
                                        │ major: 19
                     ┌──────────────────┴───────────────────┐
                     │          App Traffic / Services      │
                     │ <name>-cluster-rw / -ro / -pooler-*  │
                     └──────────────────┬───────────────────┘
                                        │
                 ┌──────────────────────┴──────────────────────┐
                 ▼ (Read-Write Port 5432)                      ▼ (Read-Only Port 5432)
       ┌────────────────────────┐                    ┌────────────────────────┐
       │   PgBouncer Pooler-RW  │                    │   PgBouncer Pooler-RO  │
       └───────────┬────────────┘                    └───────────┬────────────┘
                   │                                             │
      ┌────────────┴───────────────────────────┐                 │
      ▼ (Primary)                              ▼ (Standby 1)     ▼ (Standby 2)
┌───────────────────────────┐  Streaming     ┌──────────────────────────┐  ┌──────────────────────────┐
│ <name>-cluster-1 (pg19)   ├───────────────►│ <name>-cluster-2 (pg19)  │  │ <name>-cluster-3 (pg19)  │
└─────────────┬─────────────┘  Replication   └────────────┬─────────────┘  └──────────────────────────┘
              │ Continuous WALs                           │ ScheduledBackup
              │ (Barman Sidecar)                          │ (target: prefer-standby)
              └───────────────────┬───────────────────────┘
                                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ S3 Object Store: s3://<bucket>/<k8s-cluster>/<ns>/<name>-cluster        │
│ Barman serverName: <name>-pg<major>-backup-<index>                      │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Naming, Image Precedence & In-Place Major Upgrades

### Versionless Resource Naming

When deployed as a Helm subchart named `postgres-cluster` without `nameOverride`, the base name resolves to `<release>-postgres` (`cluster.name` helper):

- **`Cluster`:** `<release>-postgres-cluster`
- **Native CNPG Services:** `<release>-postgres-cluster-rw`, `<release>-postgres-cluster-ro`, `<release>-postgres-cluster-r`
- **CNPG Pooler Services:** `<release>-postgres-pooler-<pooler.name>`
- **Credentials Secrets:** `<release>-postgres-cluster-app` and `<release>-postgres-cluster-superuser` (when `enableSuperuserAccess: true`)
- **`ObjectStore` & `ScheduledBackup`:** `<release>-postgres-backup` and `<release>-postgres-scheduled-backup`

### Image Selection Precedence

The chart resolves the operand image cleanly across three tiers so custom overrides never collide with default catalog settings:

1. **Direct Image Override (`cluster.image.repository` or `cluster.image.tag` set):** Renders `spec.imageName` (defaulting repository to `ghcr.io/cloudnative-pg/postgresql` if only `tag` is set). Useful for PostGIS, VectorChord, or pinned custom builds without needing to blank `cluster.imageCatalogRef`.
2. **Chart-Managed `ImageCatalog` (`imageCatalog.create: true` and `imageCatalog.images` non-empty):** Renders a namespaced `ImageCatalog` and points `spec.imageCatalogRef` (`kind: ImageCatalog`) to it.
3. **External Catalog Reference (`cluster.imageCatalogRef.name` set — default):** Points `spec.imageCatalogRef` to the cluster-wide `ClusterImageCatalog` (`postgresql-standard-trixie`, `major: 19`) or custom catalog.

### In-Place Major Upgrades & Barman `serverName` Isolation

Because `pg_upgrade` generates a new PostgreSQL System ID and resets the WAL timeline to `1`, Barman Cloud cannot safely share the same `serverName` prefix across PostgreSQL major versions.

The chart derives the PostgreSQL major version from `cluster.image.tag` or `cluster.imageCatalogRef.major` and automatically scopes `serverName` to:

```text
<cluster.name>-pg<major>-backup-<index>
```

When you increment `cluster.imageCatalogRef.major` (e.g. `19` → `20`) or update `cluster.image.tag` to a higher major release on a compatible base OS, CNPG runs an automated offline in-place `pg_upgrade --link` while cleanly rotating `serverName` from `...-pg19-backup-<index>` to `...-pg20-backup-<index>` without disturbing existing older-major backups or app-facing Service/Secret names.

---

## Configuration Reference

### Cluster Core & Image Selection

| Parameter                               | Type    | Default                        | Description                                                                                                                     |
| :-------------------------------------- | :------ | :----------------------------- | :------------------------------------------------------------------------------------------------------------------------------ |
| `mode`                                  | string  | `"standalone"`                 | Operational mode: `"standalone"` or `"recovery"`.                                                                               |
| `nameOverride`                          | string  | `""`                           | Override base `<release>-postgres` resource prefix.                                                                             |
| `namespaceOverride`                     | string  | `""`                           | Override target namespace for all rendered resources (including `PrometheusRule` metadata, `expr`, and alert labels).           |
| `cluster.instances`                     | integer | `3`                            | Total cluster instances (1 primary + replicas).                                                                                 |
| `cluster.imageCatalogRef.apiGroup`      | string  | `"postgresql.cnpg.io"`         | API group of the referenced image catalog.                                                                                      |
| `cluster.imageCatalogRef.kind`          | string  | `"ClusterImageCatalog"`        | Catalog kind (`"ClusterImageCatalog"` or `"ImageCatalog"`).                                                                     |
| `cluster.imageCatalogRef.name`          | string  | `"postgresql-standard-trixie"` | Referenced catalog name (overridden by `cluster.image` or `imageCatalog.create`).                                               |
| `cluster.imageCatalogRef.major`         | integer | `19`                           | PostgreSQL major version selected from catalog (bump to trigger in-place `pg_upgrade`).                                         |
| `imageCatalog.create`                   | boolean | `false`                        | Create a namespaced `ImageCatalog` managed by the chart when `imageCatalog.images` is non-empty.                                |
| `imageCatalog.name`                     | string  | `""`                           | Custom `ImageCatalog` name (defaults to `<cluster.name>`).                                                                      |
| `imageCatalog.images`                   | list    | `[]`                           | List of `{ major, image, extensions }` entries for the chart-managed `ImageCatalog`.                                            |
| `imageCatalog.componentImages`          | list    | `[]`                           | Optional component images such as `{ key: pgbouncer, image: ... }`.                                                             |
| `cluster.image.repository`              | string  | `""`                           | Direct image repository override (defaults to `ghcr.io/cloudnative-pg/postgresql` when only `tag` is set).                      |
| `cluster.image.tag`                     | string  | `""`                           | Direct image tag override (takes precedence over catalogs and renders `spec.imageName`).                                        |
| `cluster.primaryUpdateMethod`           | string  | `"switchover"`                 | Rolling update strategy: `"switchover"` or `"restart"`.                                                                         |
| `cluster.primaryUpdateStrategy`         | string  | `"unsupervised"`               | Primary rollout mode: `"unsupervised"` or `"supervised"`.                                                                       |
| `cluster.storage.size`                  | string  | `"10Gi"`                       | Data volume size for database files.                                                                                            |
| `cluster.storage.storageClass`          | string  | `"local-storage"`              | StorageClass for data PVCs.                                                                                                     |
| `cluster.storage.resizeInUseVolumes`    | boolean | `null`                         | Override PVC online expansion behavior (`null` uses CNPG default `true`).                                                       |
| `cluster.walStorage.enabled`            | boolean | `true`                         | Dedicated storage volume for Write-Ahead Logs (WAL).                                                                            |
| `cluster.walStorage.size`               | string  | `"2Gi"`                        | Dedicated WAL volume size.                                                                                                      |
| `cluster.walStorage.storageClass`       | string  | `"local-storage"`              | StorageClass for WAL PVCs.                                                                                                      |
| `cluster.walStorage.resizeInUseVolumes` | boolean | `null`                         | Override WAL PVC online expansion behavior (`null` uses CNPG default `true`).                                                   |
| `cluster.inheritedMetadata.labels`      | object  | `{}`                           | Labels inherited by all objects created by the CNPG `Cluster` (including pods).                                                 |
| `cluster.inheritedMetadata.annotations` | object  | `{}`                           | Annotations inherited by all `Cluster` objects, merged over the automatic `match-regex.version-checker.io/postgres` annotation. |

### Lifecycle, Security & HA Options

| Parameter                           | Type    | Default                       | Description                                                                                                                                                         |
| :---------------------------------- | :------ | :---------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `cluster.enablePDB`                 | boolean | `true`                        | Enable `PodDisruptionBudget` management for cluster instances.                                                                                                      |
| `cluster.enableSuperuserAccess`     | boolean | `false`                       | Enable operator-managed `<name>-cluster-superuser` Secret (temporarily needed as `import` source).                                                                  |
| `cluster.seccompProfile`            | object  | `{"type": "RuntimeDefault"}`  | Seccomp profile applied at pod/container level (`RuntimeDefault` by default).                                                                                       |
| `cluster.podSecurityContext`        | object  | `{}`                          | Additional pod-level `SecurityContext` settings on PostgreSQL instances.                                                                                            |
| `cluster.securityContext`           | object  | `{}`                          | Additional container-level `SecurityContext` settings on PostgreSQL instances.                                                                                      |
| `cluster.affinity`                  | object  | `enablePodAntiAffinity: true` | Instance anti-affinity across nodes (`topologyKey: kubernetes.io/hostname`), pinned to control-plane nodes via `nodeSelector` and `PreferNoSchedule` `tolerations`. |
| `cluster.topologySpreadConstraints` | list    | `[]`                          | Pod topology spread constraints for scheduling across zones/hosts.                                                                                                  |
| `cluster.nodeMaintenanceWindow`     | object  | `{}`                          | Controlled node drain configuration (`inProgress`, `reusePVC`) during node OS upgrades.                                                                             |
| `cluster.startDelay`                | integer | `null`                        | Maximum startup wait in seconds (`null` uses CNPG default; accepts `0`).                                                                                            |
| `cluster.stopDelay`                 | integer | `null`                        | Maximum graceful shutdown wait in seconds (`null` uses CNPG default; accepts `0`).                                                                                  |
| `cluster.smartShutdownTimeout`      | integer | `null`                        | Seconds allocated to smart shutdown before fast shutdown (`null` uses CNPG default; accepts `0`).                                                                   |
| `cluster.switchoverDelay`           | integer | `null`                        | Seconds to wait before forcing a switchover (`null` uses CNPG default; accepts `0`).                                                                                |
| `cluster.failoverDelay`             | integer | `null`                        | Seconds to wait before promoting a new primary on failover (`null` uses CNPG default; accepts `0`).                                                                 |
| `cluster.probes`                    | object  | `{}`                          | Custom `startup`, `readiness`, and `liveness` probe overrides for instance pods.                                                                                    |
| `cluster.env` / `cluster.envFrom`   | list    | `[]`                          | Extra environment variables and `ConfigMap`/`Secret` `envFrom` sources on PostgreSQL containers.                                                                    |
| `cluster.serviceAccountName`        | string  | `""`                          | Existing ServiceAccount name (mutually exclusive with `cluster.serviceAccountTemplate`).                                                                            |
| `cluster.serviceAccountTemplate`    | object  | `{}`                          | Template to customize the operator-managed ServiceAccount (mutually exclusive with `cluster.serviceAccountName`).                                                   |
| `cluster.replicationSlots`          | object  | `{}`                          | Replication slot HA/synchronization configuration (`highAvailability`, `synchronizeReplicas`, `updateInterval`).                                                    |
| `cluster.roles`                     | list    | `[]`                          | Inline PostgreSQL roles managed via `spec.managed.roles` (alternative to standalone `roles` `DatabaseRole` CRDs).                                                   |

### PostgreSQL Engine, Auth & Extensions

| Parameter                                              | Type    | Default    | Description                                                                               |
| :----------------------------------------------------- | :------ | :--------- | :---------------------------------------------------------------------------------------- |
| `cluster.postgresql.parameters.shared_buffers`         | string  | `"128MB"`  | PostgreSQL shared buffer memory allocation.                                               |
| `cluster.postgresql.parameters.max_slot_wal_keep_size` | string  | `"2000MB"` | Max WAL size retained before slot dropping.                                               |
| `cluster.postgresql.parameters.hot_standby_feedback`   | string  | `"on"`     | Mitigate replication slot query cancellation conflicts.                                   |
| `cluster.postgresql.parameters.archive_timeout`        | string  | `"30min"`  | Force WAL segment switch after timeout when idle.                                         |
| `cluster.postgresql.parameters.checkpoint_timeout`     | string  | `"15min"`  | Maximum time between automatic WAL checkpoints.                                           |
| `cluster.postgresql.parameters.wal_compression`        | string  | `"zstd"`   | Compress full-page writes in WAL segments.                                                |
| `cluster.postgresql.extensions`                        | list    | `[]`       | CNPG 1.30 OCI `ImageVolume` extensions (`name`, `image`, `ld_library_path`, `env`, etc.). |
| `cluster.postgresql.pg_hba`                            | list    | `[]`       | Custom `pg_hba.conf` authentication rules.                                                |
| `cluster.postgresql.pg_ident`                          | list    | `[]`       | Custom `pg_ident.conf` user mapping rules.                                                |
| `cluster.postgresql.ldap`                              | object  | `{}`       | LDAP authentication configuration (`server`, `port`, `scheme`, `bindAsAuth`, etc.).       |
| `cluster.postgresql.promotionTimeout`                  | integer | `null`     | Maximum seconds to wait when promoting a standby to primary (`null` uses CNPG default).   |
| `cluster.postgresql.enableAlterSystem`                 | boolean | `false`    | Allow `ALTER SYSTEM` on cluster (debugging/troubleshooting only).                         |

### S3 Backups, Barman Sidecar & Recovery

| Parameter                                                                        | Type    | Default                          | Description                                                                                                                        |
| :------------------------------------------------------------------------------- | :------ | :------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------- |
| `backup.objectStore.enabled`                                                     | boolean | `true`                           | Enable Barman Cloud `ObjectStore` archiving.                                                                                       |
| `backup.objectStore.tier`                                                        | string  | `"a"`                            | S3 storage tier (`a`, `b`, `c`, `d`) used to derive OpenBao paths (`/s3/<tier>/keys/<destinationBucket>` and `/s3/<tier>/config`). |
| `backup.objectStore.endpointURL`                                                 | string  | `"https://a.s3.alexlebens.dev"`  | S3 endpoint URL (override in `values.yaml` per cluster/environment).                                                               |
| `backup.objectStore.destinationBucket`                                           | string  | `"postgres-backups"`             | Target S3 bucket name.                                                                                                             |
| `backup.objectStore.index`                                                       | integer | `1`                              | Numeric index used in default Barman `serverName` (`<cluster.name>-pg<major>-backup-<index>`).                                     |
| `backup.objectStore.isWALArchiver`                                               | boolean | `true`                           | Enable continuous WAL archiving to object storage (`false` for scheduled physical backups only).                                   |
| `backup.objectStore.retentionPolicy`                                             | string  | `"7d"`                           | Backup retention window.                                                                                                           |
| `backup.objectStore.data.compression`                                            | string  | `"snappy"`                       | Base backup compression algorithm (`snappy`, `gzip`, `bzip2`, or `""`).                                                            |
| `backup.objectStore.wal.compression`                                             | string  | `"snappy"`                       | WAL compression algorithm (`snappy`, `gzip`, `bzip2`, or `""`).                                                                    |
| `backup.objectStore.instanceSidecarConfiguration.env`                            | list    | `AWS_*_CHECKSUM_*=when_required` | Sidecar env vars (defaults disable AWS SDK v2 S3 checksums for Garage/non-AWS S3 compatibility).                                   |
| `backup.objectStore.instanceSidecarConfiguration.resources`                      | object  | `{}`                             | Resource requests/limits for the Barman Cloud plugin sidecar container.                                                            |
| `backup.objectStore.instanceSidecarConfiguration.retentionPolicyIntervalSeconds` | integer | `null`                           | Frequency in seconds for Barman retention enforcement (`null` uses plugin default).                                                |
| `backup.objectStore.instanceSidecarConfiguration.logLevel`                       | string  | `""`                             | Barman sidecar log level (`error`, `warning`, `info`, `debug`, `trace`).                                                           |
| `backup.objectStore.instanceSidecarConfiguration.additionalContainerArgs`        | list    | `[]`                             | Extra CLI arguments appended to the Barman Cloud sidecar container.                                                                |
| `backup.objectStore.endpointCredentials.createExternalSecret`                    | boolean | `true`                           | Fetch S3 credentials (`/s3/<tier>/keys/<destinationBucket>`) and region (`/s3/<tier>/config`) via `ExternalSecret`.                |
| `backup.scheduledBackup.enabled`                                                 | boolean | `true`                           | Enable automated `ScheduledBackup` CRD.                                                                                            |
| `backup.scheduledBackup.schedule`                                                | string  | `"0 0 0 * * *"`                  | Cron schedule (6-field with seconds).                                                                                              |
| `backup.scheduledBackup.target`                                                  | string  | `"prefer-standby"`               | Instance preference: `"prefer-standby"` (offloads IOPS from primary) or `"primary"`.                                               |
| `recovery.method`                                                                | string  | `"objectStore"`                  | Recovery bootstrap method when `mode: recovery`: `"objectStore"`, `"backup"`, or `"import"`.                                       |
| `recovery.objectStore.clusterName`                                               | string  | `""`                             | Source base cluster name (without `-cluster` suffix) for S3 recovery path & `serverName` (defaults to `cluster.name`).             |
| `recovery.objectStore.serverNameOverride`                                        | string  | `""`                             | Explicit Barman `serverName` override (e.g. restoring from a legacy versioned `...-postgresql-18-backup-1` prefix).                |

### Connection Poolers (PgBouncer)

| Parameter                      | Type    | Default     | Description                                                                                         |
| :----------------------------- | :------ | :---------- | :-------------------------------------------------------------------------------------------------- |
| `poolers[].name`               | string  | -           | Pooler resource suffix (`<cluster.name>-pooler-<name>`).                                            |
| `poolers[].type`               | string  | `"rw"`      | Service target: `"rw"` (primary) or `"ro"` (replicas).                                              |
| `poolers[].poolMode`           | string  | `"session"` | PgBouncer pool mode (`"transaction"` recommended for web workloads, or `"session"`).                |
| `poolers[].instances`          | integer | -           | Number of PgBouncer deployment replicas.                                                            |
| `poolers[].paused`             | boolean | unset       | Pause/resume PgBouncer connections without deleting the `Pooler` resource.                          |
| `poolers[].image`              | string  | unset       | Direct PgBouncer container image (mutually exclusive with `poolers[].imageCatalogRef`).             |
| `poolers[].imageCatalogRef`    | object  | unset       | Reference PgBouncer via `ClusterImageCatalog` / `ImageCatalog` (`apiGroup`, `kind`, `name`, `key`). |
| `poolers[].deploymentStrategy` | object  | unset       | Custom Kubernetes `DeploymentStrategy` (e.g. `RollingUpdate` with `maxUnavailable`).                |
| `poolers[].serviceAccountName` | string  | unset       | Existing ServiceAccount for PgBouncer pods.                                                         |
| `poolers[].serviceTemplate`    | object  | unset       | Custom metadata/annotations and spec overrides for the generated `Pooler` Service.                  |
| `poolers[].parameters`         | object  | `{}`        | PgBouncer config parameters (`max_client_conn`, `default_pool_size`, etc.).                         |

### Monitoring & Alerting

| Parameter                                            | Type    | Default | Description                                                                                                       |
| :--------------------------------------------------- | :------ | :------ | :---------------------------------------------------------------------------------------------------------------- |
| `cluster.monitoring.enabled`                         | boolean | `true`  | Enable cluster metrics and alerting resources.                                                                    |
| `cluster.monitoring.podMonitor.enabled`              | boolean | `true`  | Deploy `PodMonitor` for PostgreSQL pods.                                                                          |
| `cluster.monitoring.prometheusRule.enabled`          | boolean | `true`  | Deploy synced upstream + custom `PrometheusRule` alerts (`26` rules enabled by default).                          |
| `cluster.monitoring.prometheusRule.excludeRules`     | list    | `[]`    | List of alert names to omit (all rules enabled by default; `CNPGClusterLastFailedArchiveTimeWarning` uses `15m`). |
| `cluster.monitoring.prometheusRule.additionalLabels` | object  | `{}`    | Additional labels attached to every generated Prometheus alerting rule (e.g. `team`, `tier`).                     |
| `cluster.monitoring.customQueries`                   | list    | `[]`    | Custom PostgreSQL metric queries rendered into a `ConfigMap`.                                                     |

---

## Examples

### 1. Production High-Availability Cluster (`ClusterImageCatalog`)

A 3-node versionless HA cluster using the shared `ClusterImageCatalog`, `prefer-standby` scheduled backups, Barman sidecar resource limits, and a catalog-backed PgBouncer pooler:

```yaml
# values.yaml
postgres-cluster:
    kubernetesClusterName: cl01tl

    cluster:
        instances: 3
        imageCatalogRef:
            kind: ClusterImageCatalog
            name: postgresql-standard-trixie
            major: 19
        storage:
            storageClass: local-storage
            size: 20Gi
        walStorage:
            enabled: true
            storageClass: local-storage
            size: 5Gi
        resources:
            requests:
                cpu: 100m
                memory: 1Gi

    backup:
        objectStore:
            enabled: true
            destinationBucket: postgres-backups
            endpointURL: http://garage-cluster-a.garage-operator.svc.cluster.local:3900
            index: 1
            retentionPolicy: 14d
            instanceSidecarConfiguration:
                resources:
                    requests:
                        cpu: 10m
                        memory: 64Mi
            endpointCredentials:
                createExternalSecret: true
                externalSecretCredentialPath: /garage/home-infra/postgres-backups
        scheduledBackup:
            enabled: true
            schedule: '0 0 2 * * *' # 2:00 AM daily
            target: prefer-standby

    poolers:
        - name: rw
          type: rw
          poolMode: transaction
          instances: 2
          imageCatalogRef:
              kind: ClusterImageCatalog
              name: postgresql-standard-trixie
              key: pgbouncer
          deploymentStrategy:
              type: RollingUpdate
              rollingUpdate:
                  maxUnavailable: 1
          parameters:
              max_client_conn: '1000'
              default_pool_size: '30'
```

### 2. Custom Image Override & OCI `ImageVolume` Extensions

Use `cluster.image` for PostGIS or VectorChord images, or mount OCI extension images via `cluster.postgresql.extensions` (requires PostgreSQL 18+ and Kubernetes 1.35+ `ImageVolume` support):

```yaml
# values.yaml
postgres-cluster:
    cluster:
        image:
            repository: ghcr.io/cloudnative-pg/postgis
            tag: 19-3-system-trixie
        postgresql:
            extensions:
                - name: pgvector
                  image:
                      reference: ghcr.io/cloudnative-pg/pgvector:0.8.7-202611201143-18-trixie
```

### 3. Restoring from S3 Backup or Importing (`mode: recovery`)

Bootstrap from an S3 backup (including restoring a legacy versioned backup via `clusterName` / `serverNameOverride`), or perform a live logical `import` from an existing cluster:

```yaml
# Option A: Restore from Barman ObjectStore with PITR
postgres-cluster:
    mode: recovery

    recovery:
        method: objectStore
        objectStore:
            clusterName: homelab-postgres # Base name in S3 path metadata
            index: 1
            serverNameOverride: homelab-postgresql-18-backup-1 # Optional: restore pre-pg19 Barman serverName
            destinationBucket: postgres-backups
            endpointURL: http://garage-cluster-a.garage-operator.svc.cluster.local:3900
            endpointCredentials:
                createExternalSecret: true
                externalSecretCredentialPath: /garage/home-infra/postgres-backups
            pitrTarget:
                time: '2026-11-20 14:30:00.000000+00'

# Option B: Logical pg_dump/pg_restore import from a running cluster
# postgres-cluster:
#     mode: recovery
#     recovery:
#         method: import
#         import:
#             type: microservice
#             databases:
#                 - app
#             source:
#                 host: myapp-postgresql-18-cluster-rw.myapp.svc
#                 port: 5432
#                 username: postgres
#                 database: app
#                 sslMode: require
#                 passwordSecret:
#                     name: myapp-postgresql-18-cluster-superuser
#                     key: password
```

### 4. Declarative Databases, Schemas & Roles

Provision databases, schemas, in-database SQL extensions, and roles automatically via operator CRDs:

```yaml
# values.yaml
postgres-cluster:
    roles:
        - name: analytics_ro
          ensure: present
          login: true
          connectionLimit: 10

    databases:
        - name: app
          ensure: present
          owner: app
          extensions:
              - name: pg_trgm
        - name: analytics
          ensure: present
          owner: app
```

---

## Testing

The chart ships `helm-unittest` suites across all templates (`charts/postgres-cluster/tests/`, 9 suites / 87 tests), permissive schema validation (`values.schema.json`), and 6 feature-coverage fixtures under `charts/postgres-cluster/ci/`. Validate linting, unit tests, `kubeconform`, and `trivy` from `helm-charts/`:

```bash
mise run check-chart postgres-cluster
```

---

## Sources & References

- **Chart Repository:** [charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
- **CloudNativePG Docs:** [cloudnative-pg.io/documentation](https://cloudnative-pg.io/documentation/current/)
- **Image Catalogs & Major Upgrades:** [Image Catalogs](https://cloudnative-pg.io/documentation/current/image_catalog/) & [ImageVolume Extensions](https://cloudnative-pg.io/documentation/current/imagevolume_extensions/)
- **Barman Cloud Plugin:** [cloudnative-pg.io/plugin-barman-cloud](https://cloudnative-pg.io/plugin-barman-cloud/docs/)
- **PgBouncer Pooling:** [pgbouncer.org](https://www.pgbouncer.org/)
