---
title: s3-bucket
description: Unified S3 bucket subchart with ExternalSecret integration, multi-tier Rclone disaster recovery backups, and Ntfy alerts.
icon: simple/rclone
---

<h1 align="center">s3-bucket</h1>

<figure markdown="span">
  ![S3 Storage](/images/logos/garage.webp){ width="220" loading=lazy .no-image-shadow }
  <figcaption>Unified S3 bucket subchart with automated ExternalSecret provisioning and multi-tier Rclone backups.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket" class="md-button md-button--primary">Chart Source</a>
  <a href="../Infrastructure/Configuration/object-storage.md" class="md-button">Object Storage Architecture</a>
  <a href="../Applications/cl01tl/garage-b.md" class="md-button">Garage Cluster B</a>
</div>

</br>

## Overview

The `s3-bucket` chart provides a unified, declarative interface to configure and mount S3-compatible object storage across application workloads. Designed as an easily consumable subchart (included in application charts via `s3-bucket.enabled: true`), it abstracts away bucket target selection, OpenBao credential mapping, and automated disaster recovery replication.

Rather than managing ad-hoc scripts or separate backup cronjobs per app, this chart standardizes multi-tier disaster recovery by automatically rendering Kubernetes `CronJob` workloads running `rclone` to mirror bucket contents across local, edge, and offsite cloud storage domains.

### Key Capabilities

- **Unified Tier Targeting:** Configure the primary storage tier via single-letter tiers (`a`–`d`, e.g., `target: "b"` for in-cluster NVMe Garage, `target: "a"` for Synology bulk NAS storage).
- **Turnkey OpenBao Credential & Service Discovery Integration:** Renders an `ExternalSecret` connecting to OpenBao (`s3/<tier>/keys/<bucket>` for credentials and `s3/<tier>/config` for endpoint, region, and path-style discovery), automatically mounting `<bucket-name>-secret` into application pods with standard uppercase and kebab-case environment variables.
- **Automated Multi-Tier Rclone Backups:**
    - **Tier A (`backups.a`):** Daily replication to primary on-premise Synology NAS (`ps02sn`).
    - **Tier B (`backups.b`):** Daily replication to in-cluster Talos Garage (`cl01tl`).
    - **Tier C (`backups.c`):** Daily replication to edge Raspberry Pi Garage (`ps10rp`).
    - **Tier D (`backups.d`):** Scheduled offsite cloud DR replication to Backblaze B2 (`cs01bb`).
- **Immediate Post-Install Sync (`immediate: true`):** Optional Helm post-install/post-upgrade hook job to trigger instant data synchronization without waiting for nightly cron schedules.
- **Retention & Pruning:** Configurable age-based pruning rules (e.g. `ageToPrune: "90d"`) to purge stale archives.
- **Instant Ntfy Notifications:** Dispatches backup success/failure reports with transfer byte stats to your self-hosted [Ntfy](../Applications/cl01tl/ntfy.md) topic.
- **GitOps CORS & Static Web Hosting:** Declares CORS rules and static website configurations managed declaratively by OpenTofu.

---

## Replication Architecture

```
                               ┌───────────────────────────┐
                               │     Application Pods      │
                               │  (Kaneo, Memos, Outline)  │
                               └─────────────┬─────────────┘
                                             │ S3 Read/Write
                                             ▼
                             ┌───────────────────────────────┐
                             │    Primary Storage Target     │
                             │   Tier B: In-Cluster NVMe     │
                             │    (b.s3.alexlebens.dev)      │
                             └───────────────┬───────────────┘
                                             │
                       ┌─────────────────────┴─────────────────────┐
                       │ Scheduled Rclone Backup CronJobs          │
                       ▼                                           ▼
         ┌───────────────────────────┐               ┌───────────────────────────┐
         │      Tier A / Tier C      │               │          Tier D           │
         │  On-Prem NAS / Edge Pi    │               │    Cloud DR Backblaze B2  │
         │ (Synology / Raspberry Pi) │               │   (us-east-005 Offsite)   │
         └───────────────────────────┘               └───────────────────────────┘
```

---

## Usage in Application Helm Charts

To enable S3 object storage for an application, add `s3-bucket` to `Chart.yaml`:

```yaml
dependencies:
    - name: s3-bucket
      repository: oci://harbor.alexlebens.dev/helm-charts
      version: 1.0.0
```

Configure the bucket and replication in `values.yaml`:

```yaml
s3-bucket:
    enabled: true
    bucketName: my-app-assets
    target: b # "b" (in-cluster NVMe) or "a" (Synology NAS)
    cors:
        enabled: true
        allowedOrigins:
            - 'https://my-app.alexlebens.dev'
        allowedMethods:
            - GET
            - PUT
            - POST
            - DELETE
            - HEAD
    backups:
        a:
            enabled: true
            schedule: '0 3 * * *'
            destination:
                bucketName: my-app-assets
            exclude:
                - '*.tmp' # rendered as --exclude=*.tmp
        c:
            enabled: true
            schedule: '0 4 * * *'
            destination:
                bucketName: my-app-assets
        d:
            enabled: true
            schedule: '0 2 * * *'
            destination:
                bucketName: my-app-assets-replica
```

---

## Mounted Secret Environment Variables

When `s3-bucket` is enabled, an `ExternalSecret` renders `<bucket-name>-secret`:

| Key                                           | Description          | Example Value                  |
| --------------------------------------------- | -------------------- | ------------------------------ |
| `AWS_ACCESS_KEY_ID` / `access-key-id`         | S3 Access Key ID     | `GKba387d079a794f1a4b4d2444`   |
| `AWS_SECRET_ACCESS_KEY` / `secret-access-key` | S3 Secret Access Key | `****************`             |
| `AWS_REGION` / `region`                       | S3 Region Identifier | `garage` / `us-east-005`       |
| `ENDPOINT` / `endpoint`                       | S3 Service Endpoint  | `https://b.s3.alexlebens.dev`  |
| `PATH_STYLE` / `path-style`                   | Force Path-Style S3  | `true` / `false`               |

---

## Testing

The chart ships `helm-unittest` suites in `charts/s3-bucket/tests/` and a `ci/backups-values.yaml` scenario that enables every backup tier. A `values.schema.json` validates value types. Run them with `mise run check-chart s3-bucket` from `helm-charts/`.

---

## Sources & Links

- **Repository:** [gitea.alexlebens.dev/alexlebens/helm-charts](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
- **OCI Registry:** `oci://harbor.alexlebens.dev/helm-charts/s3-bucket`
- **Underlying Sync Tool:** [Rclone](https://rclone.org/)
