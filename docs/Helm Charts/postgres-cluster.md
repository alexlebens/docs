---
title: postgres-cluster
description: Enterprise-grade PostgreSQL clusters powered by CloudNativePG with automated S3 backups and PgBouncer pooling.
icon: simple/postgresql
---

<h1 align="center">postgres-cluster</h1>

<figure markdown="span">
  ![CloudNativePG Logo](/images/logos/cloudnative-pg.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Enterprise-grade PostgreSQL cluster management on Kubernetes using CloudNativePG.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster" class="md-button md-button--primary">Chart Source</a>
  <a href="https://cloudnative-pg.io/" class="md-button">CloudNativePG Project</a>
  <a href="../Applications/cl01tl/cloudnative-pg.md" class="md-button">CNPG Operator Doc</a>
</div>

</br>

## Overview

The `postgres-cluster` chart is a high-level wrapper chart designed to deploy production-ready, highly available PostgreSQL clusters using the [CloudNativePG (CNPG)](https://cloudnative-pg.io/) operator.

Deploying a stateful database in Kubernetes requires addressing backups, continuous write-ahead log (WAL) archiving, automated failover, connection pooling, and credential lifecycle management. This chart packages all of these concerns into a unified, GitOps-friendly interface:

- **High Availability (HA):** Deploys a 3-node primary/standby topology with streaming replication, automated quorum switchovers, pod anti-affinity, and Pod Disruption Budgets (`PodDisruptionBudget`).
- **Automated S3 Backups & WAL Archiving:** Native integration with [Barman Cloud](https://cloudnative-pg.io/documentation/current/backup_recovery/) streaming WALs continuously to [Garage S3](../Applications/cl01tl/garage-operator.md) with daily base backups and snappy compression.
- **Disaster Recovery & PITR:** Built-in support for Point-In-Time-Recovery (PITR) to restore clusters from S3 object storage backups or live database instances.
- **PgBouncer Connection Pooling:** Deploys CNPG `Pooler` resources for transaction pooling, separating traffic across dedicated read-write and read-only endpoints.
- **Declarative Database & Extension Provisioning:** Manages schemas, roles, and PostgreSQL extensions (e.g. `vector`, `pg_search`, `postgis`) directly within values.
- **Comprehensive Monitoring & Version Tracking:** Bundles Prometheus Operator `PodMonitor` resources and a production-tested `PrometheusRule` alerting suite, and automatically populates `spec.inheritedMetadata.annotations` (`match-regex.version-checker.io/postgres`, added in `v8.10.0`) based on the image tag variant (`*-standard-trixie`, PostGIS, or VectorChord) while allowing overrides via `cluster.inheritedMetadata`.

---

## Cluster Topology

```
                         ┌─────────────────────────────┐
                         │      App Traffic / Ingress  │
                         └──────────────┬──────────────┘
                                        │
                 ┌──────────────────────┴──────────────────────┐
                 ▼ (Read-Write Port 5432)                      ▼ (Read-Only Port 5432)
       ┌────────────────────────┐                    ┌────────────────────────┐
       │   PgBouncer Pooler-RW  │                    │   PgBouncer Pooler-RO  │
       └───────────┬────────────┘                    └───────────┬────────────┘
                   │                                             │
      ┌────────────┴───────────────────────────┐                 │
      ▼ (Primary)                              ▼ (Standby 1)     ▼ (Standby 2)
┌──────────────┐         Streaming Replic      ┌──────────────┐  ┌──────────────┐
│  postgres-1  ├──────────────────────────────►│  postgres-2  │  │  postgres-3  │
└──────┬───────┘                               └──────────────┘  └──────────────┘
       │ Continuous WALs
       │ & Scheduled Base Backups
       ▼
┌──────────────────────────────────────────────┐
│  Garage S3 Bucket: `postgres-backups`        │
└──────────────────────────────────────────────┘
```

---

## Configuration Reference

### Cluster Core

| Parameter                               | Type    | Default                               | Description                                                                                                                                |
| :-------------------------------------- | :------ | :------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------- |
| `mode`                                  | string  | `"standalone"`                        | Operational mode: `"standalone"` or `"recovery"`.                                                                                          |
| `cluster.instances`                     | integer | `3`                                   | Total cluster instances (1 primary + replicas).                                                                                            |
| `cluster.image.repository`              | string  | `"ghcr.io/cloudnative-pg/postgresql"` | PostgreSQL container image.                                                                                                                |
| `cluster.image.tag`                     | string  | `"18.7-standard-trixie"`              | PostgreSQL release tag.                                                                                                                    |
| `cluster.primaryUpdateMethod`           | string  | `"switchover"`                        | Rolling update strategy: `switchover` or `restart`.                                                                                        |
| `cluster.storage.size`                  | string  | `"10Gi"`                              | Data volume size for database files.                                                                                                       |
| `cluster.storage.storageClass`          | string  | `"local-path"`                        | StorageClass for persistent volume claims.                                                                                                 |
| `cluster.walStorage.enabled`            | boolean | `true`                                | Dedicated storage volume for Write-Ahead Logs (WAL).                                                                                       |
| `cluster.walStorage.size`               | string  | `"2Gi"`                               | Dedicated WAL volume size.                                                                                                                 |
| `cluster.inheritedMetadata.labels`      | object  | `{}`                                  | Labels inherited by all objects created by the CNPG Cluster (including pods).                                                              |
| `cluster.inheritedMetadata.annotations` | object  | `{}`                                  | Annotations inherited by all CNPG Cluster objects, merged over the chart's automatic `match-regex.version-checker.io/postgres` annotation. |

### PostgreSQL Engine Parameters

| Parameter                                              | Type   | Default    | Description                                             |
| :----------------------------------------------------- | :----- | :--------- | :------------------------------------------------------ |
| `cluster.postgresql.parameters.shared_buffers`         | string | `"128MB"`  | PostgreSQL shared buffer memory allocation.             |
| `cluster.postgresql.parameters.max_slot_wal_keep_size` | string | `"2000MB"` | Max WAL size retained before slot dropping.             |
| `cluster.postgresql.parameters.hot_standby_feedback`   | string | `"on"`     | Mitigate replication slot query cancellation conflicts. |

### S3 Backups & WAL Archiving

| Parameter                                                             | Type    | Default                                  | Description                                                    |
| :-------------------------------------------------------------------- | :------ | :--------------------------------------- | :------------------------------------------------------------- |
| `backup.objectStore.enabled`                                          | boolean | `true`                                   | Enable Barman Cloud object store archiving.                    |
| `backup.objectStore.endpointURL`                                      | string  | `"http://garage-cluster-a..."`           | Internal S3 endpoint URL.                                      |
| `backup.objectStore.destinationBucket`                                | string  | `"postgres-backups"`                     | Target S3 bucket name.                                         |
| `backup.objectStore.retentionPolicy`                                  | string  | `"7d"`                                   | Backup retention window.                                       |
| `backup.objectStore.data.compression`                                 | string  | `"snappy"`                               | Compression algorithm (`snappy`, `gzip`, `bzip2`).             |
| `backup.scheduledBackup.enabled`                                      | boolean | `true`                                   | Enable automated daily scheduled base backups.                 |
| `backup.scheduledBackup.schedule`                                     | string  | `"0 0 0 * * *"`                          | Daily midnight cron backup schedule.                           |
| `backup.objectStore.endpointCredentials.createExternalSecret`         | boolean | `true`                                   | Fetch S3 credentials via ExternalSecrets.                      |
| `backup.objectStore.endpointCredentials.externalSecretCredentialPath` | string  | `"/ps02sn/garage/keys/postgres-backups"` | OpenBao path containing `ACCESS_KEY_ID` & `ACCESS_SECRET_KEY`. |

### Connection Poolers (PgBouncer)

PgBouncer instances can be configured under the `poolers` list:

| Parameter                                | Type    | Default         | Description                                            |
| :--------------------------------------- | :------ | :-------------- | :----------------------------------------------------- |
| `poolers[].name`                         | string  | -               | Pooler service name (e.g. `rw`, `ro`).                 |
| `poolers[].type`                         | string  | `"rw"`          | Traffic target: `"rw"` (primary) or `"ro"` (replicas). |
| `poolers[].poolMode`                     | string  | `"transaction"` | Connection pooling mode: `transaction` or `session`.   |
| `poolers[].instances`                    | integer | `3`             | PgBouncer pod count for high availability.             |
| `poolers[].parameters.max_client_conn`   | string  | `"1000"`        | Max simultaneous client connections.                   |
| `poolers[].parameters.default_pool_size` | string  | `"25"`          | Server connections per user/database pair.             |

---

## Examples

### 1. Production High-Availability Cluster

A 3-node HA cluster with separate WAL storage, Garage S3 backups, and dedicated PgBouncer poolers:

```yaml
# values.yaml
nameOverride: homelab-postgres
kubernetesClusterName: cl01tl

cluster:
    instances: 3
    storage:
        storageClass: local-path
        size: 20Gi
    walStorage:
        enabled: true
        storageClass: local-path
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
        retentionPolicy: 14d
        endpointCredentials:
            createExternalSecret: true
            externalSecretCredentialPath: /garage/home-infra/postgres-backups
    scheduledBackup:
        enabled: true
        schedule: '0 0 2 * * *' # 2:00 AM daily

poolers:
    - name: rw
      type: rw
      poolMode: transaction
      instances: 2
      parameters:
          max_client_conn: '1000'
          default_pool_size: '30'
```

### 2. Restoring a Cluster from S3 Backup (`mode: recovery`)

To bootstrap a new cluster or recover after disaster using existing S3 backup data:

```yaml
# values.yaml
mode: recovery
nameOverride: postgres-recovered

recovery:
    method: objectStore
    objectStore:
        clusterName: homelab-postgres # Name of original cluster in backup metadata
        destinationBucket: postgres-backups
        endpointURL: http://garage-cluster-a.garage-operator.svc.cluster.local:3900
        endpointCredentials:
            createExternalSecret: true
            externalSecretCredentialPath: /garage/home-infra/postgres-backups
        pitrTarget:
            time: '2026-09-15 14:30:00.000000+00' # Optional PITR timestamp
```

### 3. Declarative Databases & Extensions

Provision multiple application databases with specific extensions automatically on startup:

```yaml
# values.yaml
databases:
    - name: immich
      owner: immich
      extensions:
          - name: vector
            version: '0.8.0'
    - name: gitea
      owner: gitea
```

---

## Testing

The chart ships `helm-unittest` suites in `charts/postgres-cluster/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders its helm-unittest suites. Run everything with `mise run check-chart postgres-cluster` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
- **CloudNativePG Docs:** [cloudnative-pg.io/documentation](https://cloudnative-pg.io/documentation/current/)
- **Barman Cloud:** [pgbarman.org](https://pgbarman.org/)
- **PgBouncer Pooling:** [pgbouncer.org](https://www.pgbouncer.org/)
