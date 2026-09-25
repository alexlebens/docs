---
title: garage-bucket
description: Automated Garage S3 bucket provisioning with declarative credentials and multi-tier Rclone backups.
icon: material/server-network
---

<h1 align="center">garage-bucket</h1>

<figure markdown="span">
  ![Garage Logo](/images/logos/garage.webp){ width="220" loading=lazy .no-image-shadow }
  <figcaption>Declarative S3 bucket provisioning via Garage Operator with integrated offsite Rclone replication.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket" class="md-button md-button--primary">Chart Source</a>
  <a href="https://garagehq.deuxfleurs.fr/" class="md-button">Garage Object Store</a>
  <a href="../Applications/cl01tl/garage-operator.md" class="md-button">Garage Operator Doc</a>
</div>

</br>

## Overview

The `garage-bucket` chart provides an automated, declarative interface to create and manage S3-compatible object storage buckets using the [Garage Operator](https://github.com/rajsinghtech/garage-operator) on Kubernetes.

Beyond creating the `GarageBucket` and `GarageKey` resources, this chart packages a production-grade disaster recovery system: it automatically configures Kubernetes `CronJob` workloads running `rclone` to mirror bucket data across multiple failure domains (such as a remote Raspberry Pi cluster node and Backblaze B2 offsite storage), complete with age-based pruning and Ntfy status notifications.

### Key Capabilities

- **Declarative S3 Buckets:** Automates `GarageBucket`, `GarageKey`, and `GarageReferenceGrant` CRDs within the application's namespace.
- **OpenBao Credential Integration:** Synchronizes bucket access keys directly with OpenBao using External Secrets Operator, allowing both importing existing keys or auto-generating new ones.
- **Multi-Tier Rclone Backups:**
    - **Primary Backup:** Replicates bucket data to a local or on-premises secondary Garage instance (e.g. over Tailscale to [ps10rp](../Hardware/Raspberry%20Pi/ps10rp.md)).
    - **Secondary Backup:** Replicates bucket data to cloud offsite storage (e.g. Backblaze B2).
- **Retention & Pruning:** Built-in pruning jobs to delete files exceeding a configured age (e.g. `90d`).
- **Ntfy Alerts:** Dispatches instant notifications on backup successes or failures to your self-hosted [Ntfy](../Applications/cl01tl/ntfy.md) server.
- **Lifecycle & Quota Management:** Enforces S3 multipart upload cleanup, optional object expiration, and storage limits.
- **Optional CORS & Static Web Hosting:** Applies S3 CORS policies via a post-install AWS CLI hook and configures static web endpoints.

---

## Replication Architecture

```
                               ┌───────────────────────────┐
                               │     Kubernetes Pods       │
                               │  (Gitea, Outline, Kaneo)  │
                               └─────────────┬─────────────┘
                                             │ S3 Read/Write
                                             ▼
                             ┌───────────────────────────────┐
                             │    Local Garage S3 Cluster    │
                             │ (cl01tl NVMe / Ceph Storage)  │
                             └───────────────┬───────────────┘
                                             │
                       ┌─────────────────────┴─────────────────────┐
                       │ Scheduled Rclone Backup CronJobs          │
                       ▼                                           ▼
         ┌───────────────────────────┐               ┌───────────────────────────┐
         │      Primary Backup       │               │     Secondary Backup      │
         │ Remote Garage Instance    │               │  Backblaze B2 (Offsite)   │
         │ (e.g. ps10rp via Tailscale)│              │  (Encrypted S3 Bucket)    │
         └─────────────┬─────────────┘               └─────────────┬─────────────┘
                       │                                           │
                       └─────────────────────┬─────────────────────┘
                                             ▼
                               ┌───────────────────────────┐
                               │    Ntfy Push Alerts       │
                               │  (Job Status & Failures)  │
                               └───────────────────────────┘
```

---

## Configuration Reference

### Bucket & Garage Cluster

| Parameter                 | Type    | Default              | Description                                                       |
| :------------------------ | :------ | :------------------- | :---------------------------------------------------------------- |
| `bucketName`              | string  | `""`                 | Name of bucket to create. Defaults to `.Release.Name`.            |
| `garageCluster.name`      | string  | `"garage-cluster-a"` | Name of target `GarageCluster` resource.                          |
| `garageCluster.namespace` | string  | `"garage-operator"`  | Namespace where Garage Operator runs.                             |
| `referenceGrant.enabled`  | boolean | `true`               | Creates a `GarageReferenceGrant` enabling cross-namespace access. |

### ExternalSecrets & OpenBao

| Parameter                                | Type    | Default                | Description                                              |
| :--------------------------------------- | :------ | :--------------------- | :------------------------------------------------------- |
| `externalSecret.enabled`                 | boolean | `true`                 | Sync credentials with OpenBao/Vault via ExternalSecrets. |
| `externalSecret.storeName`               | string  | `"openbao"`            | ClusterSecretStore name.                                 |
| `externalSecret.secretPathPrefix`        | string  | `"/garage/home-infra"` | Path prefix. Generates `<prefix>/<bucketName>`.          |
| `externalSecret.accessKeyIdProperty`     | string  | `"ACCESS_KEY_ID"`      | Key for S3 Access Key ID.                                |
| `externalSecret.secretAccessKeyProperty` | string  | `"ACCESS_SECRET_KEY"`  | Key for S3 Secret Access Key.                            |

### Multi-Tier Rclone Backups

The `backups` section supports two destinations: `primary` and `secondary`.

| Parameter                                  | Type    | Default                            | Description                                            |
| :----------------------------------------- | :------ | :--------------------------------- | :----------------------------------------------------- |
| `backups.primary.enabled`                  | boolean | `false`                            | Enable primary scheduled backup replication.           |
| `backups.primary.cronJob.schedule`         | string  | `"0 0 * * *"`                      | Cron schedule (defaults to midnight).                  |
| `backups.primary.cronJob.timeZone`         | string  | `"America/Chicago"`                | Timezone for CronJob execution.                        |
| `backups.primary.destination.endpoint`     | string  | `"https://garage-ps10rp..."`       | Primary destination S3 endpoint URL.                   |
| `backups.primary.destination.bucketName`   | string  | `""`                               | Target bucket name at destination.                     |
| `backups.primary.prune.enabled`            | boolean | `false`                            | Enable age-based pruning job.                          |
| `backups.primary.prune.ageToPrune`         | string  | `"90d"`                            | Maximum age of files to keep.                          |
| `backups.secondary.enabled`                | boolean | `false`                            | Enable secondary scheduled backup (e.g. Backblaze B2). |
| `backups.secondary.destination.endpoint`   | string  | `"s3.us-east-005.backblazeb2.com"` | Secondary destination endpoint.                        |
| `backups.secondary.destination.bucketName` | string  | `""`                               | Target bucket name in Backblaze B2.                    |

### Lifecycle & Quotas

| Parameter                                      | Type    | Default | Description                                       |
| :--------------------------------------------- | :------ | :------ | :------------------------------------------------ |
| `lifecycle.abortIncompleteMultipartUploadDays` | integer | `7`     | Deletes failed multipart chunks after X days.     |
| `lifecycle.expirationDays`                     | integer | `0`     | Delete all objects after X days (`0` = disabled). |
| `quotas.maxSize`                               | string  | `""`    | Maximum total size (e.g., `100Gi`).               |
| `quotas.maxObjects`                            | string  | `""`    | Maximum number of objects.                        |

---

## Examples

### 1. Simple Application Asset Bucket

A lightweight bucket for an application (e.g. web assets or avatar storage) where credentials are automatically saved in OpenBao:

```yaml
# values.yaml
bucketName: outline-assets

garageCluster:
    name: garage-cluster-a
    namespace: garage-operator

lifecycle:
    abortIncompleteMultipartUploadDays: 7
```

### 2. Production Bucket with Dual-Tier Offsite Replication

Full disaster recovery configuration used for critical applications like [Gitea](../Applications/cl01tl/gitea.md) and [Volsync](../Applications/cl01tl/volsync.md):

```yaml
# values.yaml
bucketName: gitea-assets

garageCluster:
    name: garage-cluster-a
    namespace: garage-operator

externalSecret:
    enabled: true
    secretPathPrefix: /garage/home-infra

backups:
    # Primary backup: replicated nightly to secondary Raspberry Pi Garage node
    primary:
        enabled: true
        cronJob:
            schedule: '0 2 * * *'
            timeZone: 'America/Chicago'
        destination:
            endpoint: 'https://garage-ps10rp.boreal-beaufort.ts.net:3900'
            bucketName: 'gitea-assets-remote'
        prune:
            enabled: true
            ageToPrune: '90d'

    # Secondary backup: replicated weekly to Backblaze B2
    secondary:
        enabled: true
        cronJob:
            schedule: '0 4 * * 0'
            timeZone: 'America/Chicago'
        destination:
            endpoint: 's3.us-east-005.backblazeb2.com'
            bucketName: 'alexlebens-b2-gitea-assets'

ntfy:
    enabled: true
```

### 3. S3 Bucket with Static Website Hosting & CORS

Configure a bucket for public web assets or documentation hosting:

```yaml
# values.yaml
bucketName: web-assets

website:
    enabled: true
    indexDocument: index.html
    errorDocument: 404.html

cors:
    enabled: true
    policy: |
        {
          "CORSRules": [
            {
              "AllowedHeaders": ["*"],
              "AllowedMethods": ["GET", "HEAD"],
              "AllowedOrigins": ["https://*.alexlebens.dev"],
              "MaxAgeSeconds": 3600
            }
          ]
        }
```

---

## Sources & References

- **Chart Repository:** [charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
- **Garage Object Store:** [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
- **Garage Operator:** [github.com/rajsinghtech/garage-operator](https://github.com/rajsinghtech/garage-operator)
- **Rclone:** [github.com/rclone/rclone](https://github.com/rclone/rclone)
