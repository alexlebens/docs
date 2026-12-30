---
title: Adding an S3 Bucket
description: Developer guide for provisioning, configuring, and migrating application S3 object storage buckets
icon: material/folder-plus-outline
---

<h1 align="center">Adding an S3 Bucket</h1>

</br>

### Quickstart: 3-Step Setup

Follow these three steps to provision an S3 bucket and inject credentials into your application pod.

#### Step 1: Add Subchart Dependency

In your application's `Chart.yaml` (under `clusters/cl01tl/helm/<app>/Chart.yaml`), add the `s3-bucket` dependency:

```yaml
dependencies:
    - name: s3-bucket
      repository: oci://harbor.alexlebens.dev/helm-charts
      version: 0.2.0
```

#### Step 2: Configure Values

In your `values.yaml` (under `clusters/cl01tl/helm/<app>/values.yaml`), enable and configure the `s3-bucket` block:

```yaml
s3-bucket:
    enabled: true
    bucketName: 'my-app-assets' # Defaults to .Release.Name if omitted
    target: 'b' # Preferred single-letter: "b" (cluster) or "a" (Synology NAS)

    # Optional: Offsite DR backup to Backblaze B2 (Tier D)
    backups:
        d:
            enabled: true
            immediate: true # Runs an immediate backup Job on install/upgrade
            schedule: '0 2 * * *'
```

> [!TIP]
> **Minimal "Just Works" Setup:**
> If you only require standard in-cluster storage for your application, all you need in `values.yaml` is:
>
> ```yaml
> s3-bucket:
>     enabled: true
> ```
>
> OpenTofu automatically creates the bucket on Tier B (`b_cl01tl`), generates dedicated access keys, grants full bucket permissions, and synchronizes credentials to OpenBao (`cl01tl/garage/keys/<bucket>`), which the subchart injects directly into `<release-name>-secret`.
>
> Both single-letter shorthands (`a`, `b`, `c`, `d`) and full location identifiers (`a_ps02sn`, `b_cl01tl`, `c_ps10rp`, `d_cs01bb`) are supported interchangeably. Prefer single letters in `values.yaml` for concise configuration.

#### Step 3: Reference the Injected Secret in Your Application

The subchart automatically creates a Kubernetes Secret named `<bucket-name>-secret`. Reference it in your container environment:

```yaml
env:
    - name: S3_ENDPOINT
      valueFrom:
          secretKeyRef:
              name: my-app-assets-secret
              key: endpoint
    - name: S3_BUCKET
      value: my-app-assets
    - name: S3_REGION
      valueFrom:
          secretKeyRef:
              name: my-app-assets-secret
              key: region
    - name: S3_ACCESS_KEY_ID
      valueFrom:
          secretKeyRef:
              name: my-app-assets-secret
              key: AWS_ACCESS_KEY_ID
    - name: S3_SECRET_ACCESS_KEY
      valueFrom:
          secretKeyRef:
              name: my-app-assets-secret
              key: AWS_SECRET_ACCESS_KEY
```

> [!NOTE]
> The secret also exposes kebab-case keys (`access-key-id`, `secret-access-key`) for applications that expect them.

---

### Choosing the Right Target Tier

| Target Tier | Full ID    | Placement               | Intended Workloads                                                | Storage Engine                         |
| ----------- | ---------- | ----------------------- | ----------------------------------------------------------------- | -------------------------------------- |
| `b`         | `b_cl01tl` | In-Cluster (`cl01tl`)   | Interactive web app assets, avatars, small uploads, attachments   | 3x NVMe/SSD replicated Ceph/Local-Path |
| `a`         | `a_ps02sn` | On-Prem NAS (`ps02sn`)  | Databases, Loki logs, Thanos metrics, VolSync restic repositories | Synology Btrfs RAID                    |
| `c`         | `c_ps10rp` | Raspberry Pi (`ps10rp`) | Secondary on-prem replication, isolated mirrors                   | Dedicated Pi SSD                       |
| `d`         | `d_cs01bb` | Cloud B2 (`cs01bb`)     | Offsite disaster recovery, remote archival                        | Backblaze B2 (`us-east-005`)           |

---

### Enabling CORS & Static Website Hosting

If your application requires browser-based direct uploads or serves static HTML/assets from S3, configure `cors` and `website`:

```yaml
s3-bucket:
    enabled: true
    bucketName: 'web-assets'
    target: 'a'

    website:
        enabled: true
        indexDocument: 'index.html'
        errorDocument: 'error.html'

    cors:
        enabled: true
        allowedOrigins:
            - 'https://alexlebens.dev'
            - 'https://*.alexlebens.dev'
        allowedMethods:
            - 'GET'
            - 'HEAD'
        allowedHeaders:
            - '*'
        exposeHeaders:
            - 'ETag'
        maxAgeSeconds: 3600
```

OpenTofu will automatically apply `aws_s3_bucket_cors_configuration` and `aws_s3_bucket_website_configuration` to the S3 bucket during CI deployment.

---

### Migrating a Bucket Between Tiers (`a` → `b`)

> [!TIP]
> For a complete walkthrough including pre-migration data replication, built-in CronJob syncing, and legacy operator CRD cleanup, see the [Migrating an S3 Bucket Target](migrating-a-bucket.md) guide.

To migrate an application bucket from Synology A to Cluster B:

1. **Replicate Data**: Sync existing objects to the destination tier prior to switching (e.g. via temporary backup CronJob or `rclone sync`).
2. **Update Target**: In the application's `values.yaml`, change `target: "a"` to `target: "b"`.
3. **OpenTofu Provisioning**: On merge, OpenTofu provisions the new bucket and access keys on Cluster B and updates OpenBao credentials.
4. **App Restart**: Restart the application deployment to pick up the updated endpoint and keys.

---

### Troubleshooting

#### Checking OpenTofu PR Plan Output

When you open a merge request modifying `values.yaml`, the `tofu-buckets-plan` GitLab CI job runs `tofu plan`. Check the merge request pipeline job log in GitLab to confirm:

- `garage_bucket.<target>["<app>"]` will be created.
- `garage_key.<target>["<app>"]` will be created.
- `vault_kv_secret_v2.<target>_credentials["<app>"]` will be synced to OpenBao.

#### Verifying ExternalSecret Synchronization

Verify that the `ExternalSecret` has successfully synced credentials from OpenBao into Kubernetes:

```bash
kubectl get externalsecret -n <app-namespace>
```

Expected output:

```text
NAME                 STORE      REFRESH INTERVAL   STATUS         READY
my-app-assets-secret openbao    1h                 SecretSynced   True
```

If status is `SecretSyncedError`, check the ExternalSecrets controller logs:

```bash
kubectl describe externalsecret my-app-assets-secret -n <app-namespace>
```
