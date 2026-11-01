---
title: PSMDB Operator
description: >-
    Percona Server for MongoDB Operator automating the deployment, scaling, and backups of MongoDB replica sets on Kubernetes.
icon: simple/mongodb
---

<h1 align="center">PSMDB Operator</h1>

<figure markdown="span">
  ![Percona Operator for MongoDB](/images/logos/mongodb.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automates the deployment, scaling, and backups of Percona Server for MongoDB replica sets.</figcaption>
</figure>

</br>

## Notes

The **Percona Server for MongoDB Operator** (PSMDB Operator) provides Kubernetes-native automation for managing highly available, enterprise-grade MongoDB replica sets.

### Key Features

- **Cluster-Wide Management:** Deployed with `watchAllNamespaces: true` to discover and reconcile `PerconaServerMongoDB` Custom Resources across all application namespaces.
- **Privacy & Telemetry:** Telemetry reporting is disabled (`disableTelemetry: true`).
- **Automated S3 Backups:** Bundles the [`s3-bucket`](../../Helm%20Charts/s3-bucket.md) subchart to provision the shared `mongodb-backups` S3 bucket on Tier A Synology NAS ([`garage-a`](./garage-a.md)), with automated daily replication to remote backup storage.
- **Application Workloads:** Powers database storage for stateful applications such as [Komodo](./komodo.md), which uses a 3-member replica set (`rs0`) with Percona Backup for MongoDB (PBM) streaming automated snapshots to S3.
- **Monitoring & Observability:** Database instances deploy `percona/mongodb_exporter` sidecars scraped via Prometheus `PodMonitor` resources, feeding an in-depth Grafana dashboard (`mongodb-overview`) tracking active client locks, WiredTiger cache pressure, replication lag, and network throughput.

## Deployed Resources

| Component              | Details                     |
| ---------------------- | --------------------------- |
| **Compute (Requests)** | `100m` CPU / `150Mi` Memory |
| **Observability**      | Grafana Dashboard           |

## Schedules & Backups

| Job Type                  | Schedule     |
| ------------------------- | ------------ |
| S3 Backups (Backblaze B2) | `5 2 * * 6`  |
| S3 Backups (Raspberry Pi) | `35 2 * * 6` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.23.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/psmdb-operator)
- **App Sources:**
    - [github.com/percona/percona-server-mongodb-operator](https://github.com/percona/percona-server-mongodb-operator)
    - [github.com/percona/percona-helm-charts/tree/main/charts/psmdb-operator](https://github.com/percona/percona-helm-charts/tree/main/charts/psmdb-operator)
    - [github.com/percona/percona-helm-charts/tree/main/charts/psmdb-operator-crds](https://github.com/percona/percona-helm-charts/tree/main/charts/psmdb-operator-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
