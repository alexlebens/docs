---
title: rclone-bucket
description: Scheduled S3 bucket replication and synchronization CronJob powered by Rclone with OpenBao secrets and Ntfy alerts.
icon: material/sync
---

<h1 align="center">rclone-bucket</h1>

<figure markdown="span">
  ![Rclone Logo](/images/logos/rclone.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Scheduled S3 bucket-to-bucket synchronization CronJob powered by Rclone.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket" class="md-button md-button--primary">Chart Source</a>
  <a href="https://rclone.org/" class="md-button">Rclone Project</a>
</div>

</br>

## Overview

The `rclone-bucket` chart deploys a standalone Kubernetes `CronJob` running [Rclone](https://rclone.org/) to replicate and synchronize objects between two S3-compatible storage endpoints.

While the `garage-bucket` chart includes an embedded backup mechanism for Garage buckets, `rclone-bucket` serves as a versatile, independent synchronization engine. It can sync any S3 source to any S3 destination—such as mirroring buckets across physical clusters, creating cold offsite copies in Backblaze B2, or syncing data between cloud providers.

### Key Capabilities

- **Scheduled Synchronization:** Executes `rclone sync` or `rclone copy` on a user-defined cron schedule with configurable time zones and backoff limits.
- **Dual ExternalSecrets Integration:** Dynamically pulls both source and destination endpoints, access keys, and regions from OpenBao/Vault.
- **Automated Failure Alerting:** Integrates with [Ntfy](../Applications/cl01tl/ntfy.md) to send push notifications on job outcomes and provides a `PrometheusRule` to alert if replication fails.
- **Age-Based Pruning:** Includes an optional pruning job to enforce data retention limits (e.g. deleting files older than 90 days) on the destination bucket.

---

## Architecture & Data Flow

```
                      ┌────────────────────────────┐
                      │    Kubernetes CronJob      │
                      │   (Scheduled Execution)    │
                      └─────────────┬──────────────┘
                                    │
                       Loads Secret │ via ExternalSecret
                       from OpenBao ▼
                      ┌────────────────────────────┐
                      │       Rclone Pod           │
                      └───────┬────────────┬───────┘
                              │            │
            Read Source Data  │            │ Stream Mirror Data
            (e.g. In-Cluster) │            │ (e.g. Cloud S3)
                              ▼            ▼
             ┌──────────────────┐        ┌──────────────────┐
             │  Source Bucket   │───────►│Destination Bucket│
             │ (Local Garage S3)│        │  (Backblaze B2)  │
             └──────────────────┘        └──────────────────┘
                              │
                              │ On Success / Failure
                              ▼
                      ┌──────────────────┐
                      │ Ntfy Push Alert  │
                      └──────────────────┘
```

---

## Configuration Reference

### Schedule & CronJob Settings

| Parameter              | Type    | Default             | Description                                           |
| :--------------------- | :------ | :------------------ | :---------------------------------------------------- |
| `cronJob.schedule`     | string  | `"0 0 * * *"`       | 5-part cron schedule. Default is midnight daily.      |
| `cronJob.timeZone`     | string  | `"America/Chicago"` | Time zone for cron evaluation.                        |
| `cronJob.backoffLimit` | integer | `3`                 | Maximum retry attempts before marking the job failed. |
| `cronJob.suspend`      | boolean | `false`             | Temporarily pause scheduled executions.               |

### Source & Destination S3 Buckets

| Parameter                           | Type    | Default    | Description                                            |
| :---------------------------------- | :------ | :--------- | :----------------------------------------------------- |
| `rclone.source.bucketName`          | string  | `"bucket"` | Name of source S3 bucket.                              |
| `rclone.source.forcePathStyle`      | boolean | `true`     | Enforce path-style S3 URLs (`endpoint/bucket`).        |
| `rclone.source.providerType`        | string  | `"Other"`  | Rclone provider type (`AWS`, `Other`, `Wasabi`, `B2`). |
| `rclone.destination.bucketName`     | string  | `"bucket"` | Name of target destination S3 bucket.                  |
| `rclone.destination.forcePathStyle` | boolean | `true`     | Enforce path-style S3 URLs.                            |
| `rclone.destination.providerType`   | string  | `"Other"`  | Destination Rclone provider type.                      |

### Secret Management (OpenBao & ExternalSecrets)

The chart provisions separate source and destination configurations:

| Parameter                                            | Type    | Default         | Description                                     |
| :--------------------------------------------------- | :------ | :-------------- | :---------------------------------------------- |
| `secret.externalSecret.enabled`                      | boolean | `true`          | Fetch credentials via ExternalSecrets Operator. |
| `secret.externalSecret.storeName`                    | string  | `"openbao"`     | ClusterSecretStore name.                        |
| `secret.externalSecret.source.config.path`           | string  | `"/config"`     | OpenBao path for source S3 endpoint.            |
| `secret.externalSecret.source.credentials.path`      | string  | `"/credential"` | OpenBao path for source access keys.            |
| `secret.externalSecret.destination.config.path`      | string  | `"/config"`     | OpenBao path for destination S3 endpoint.       |
| `secret.externalSecret.destination.credentials.path` | string  | `"/credential"` | OpenBao path for destination access keys.       |

### Notifications & Monitoring

| Parameter                           | Type    | Default    | Description                                     |
| :---------------------------------- | :------ | :--------- | :---------------------------------------------- |
| `ntfy.enabled`                      | boolean | `true`     | Dispatch notifications to Ntfy server.          |
| `ntfy.externalSecret.topicProperty` | string  | `"rclone"` | Ntfy topic property in OpenBao.                 |
| `prometheusRule.enabled`            | boolean | `true`     | Deploy PrometheusRule to alert on job failures. |
| `prune.enabled`                     | boolean | `false`    | Enable automated age-based file pruning.        |
| `prune.ageToPrune`                  | string  | `"90d"`    | Maximum object retention window.                |

---

## Examples

### 1. Local S3 to Backblaze B2 Nightly Sync

A complete homelab configuration mirroring an in-cluster S3 bucket to Backblaze B2:

```yaml
# values.yaml
nameOverride: immich-b2-sync

cronJob:
    schedule: '0 3 * * *' # Run at 3:00 AM daily
    timeZone: 'America/Chicago'

rclone:
    source:
        bucketName: immich-library
        providerType: Other
        forcePathStyle: true
    destination:
        bucketName: alexlebens-immich-offsite
        providerType: Other
        forcePathStyle: true

secret:
    externalSecret:
        enabled: true
        storeName: openbao
        source:
            config:
                path: /garage/config
                endpointProperty: ENDPOINT_LOCAL
            credentials:
                path: /garage/home-infra/immich-library
                keyIdProperty: ACCESS_KEY_ID
                secretKeyProperty: ACCESS_SECRET_KEY
        destination:
            config:
                path: /backblaze/config
                endpointProperty: ENDPOINT_REMOTE
            credentials:
                path: /backblaze/home-infra/immich-backup
                keyIdProperty: ACCESS_KEY_ID
                secretKeyProperty: ACCESS_SECRET_KEY
                regionProperty: ACCESS_REGION

ntfy:
    enabled: true

prometheusRule:
    enabled: true
```

### 2. Standalone Prune Job

Run an age-based retention cleanup job on a staging bucket without running continuous sync:

```yaml
# values.yaml
cronJob:
    schedule: '0 1 * * 0' # Weekly on Sunday

prune:
    enabled: true
    ageToPrune: '30d'
    include: '*.tar.gz'

rclone:
    destination:
        bucketName: temp-snapshots
```

---

## Sources & References

- **Chart Repository:** [charts/rclone-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket)
- **Rclone Documentation:** [rclone.org/docs](https://rclone.org/docs/)
- **Docker Image:** [hub.docker.com/r/rclone/rclone](https://hub.docker.com/r/rclone/rclone)
