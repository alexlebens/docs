---
title: Migrating an S3 Bucket Target
description: Guide for backing up, replicating data, and migrating S3 bucket targets between storage tiers
icon: material/swap-horizontal
---

<h1 align="center">Migrating an S3 Bucket Target</h1>

</br>

When an application's object storage tier changes (for example, moving from `b_cl01tl` in-cluster Garage to `a_ps02sn` Synology NAS Garage), the migration process requires two distinct actions:

1. **Data Replication**: Syncing existing objects from the source bucket to the destination tier.
2. **Target Swap**: Updating the configuration so OpenTofu, ExternalSecrets, and the application point to the new endpoint and credentials.

> [!IMPORTANT]
> Changing `target` in Helm or OpenTofu provisions the new bucket and points the application to it, but **does not automatically transfer existing data** between independent storage clusters. You must replicate the data before or during the swap.

---

## Target Tiers Reference

| Tier Shorthand | Target ID | Endpoint | Description |
|---|---|---|---|
| `a` | `a_ps02sn` | `http://synology.alexlebens.dev:3900` / `https://a.s3.alexlebens.dev` | Synology NAS Garage (bulk storage, metrics, backups) |
| `b` | `b_cl01tl` | `http://garage-cluster-b.garage-operator:3900` | In-Cluster Talos Garage (low-latency app assets) |
| `c` | `c_ps10rp` | `http://ps10rp.alexlebens.dev:3900` | Raspberry Pi Garage (secondary on-prem target) |
| `d` | `d_cs01bb` | `https://s3.us-east-005.backblazeb2.com` | Backblaze B2 (offsite disaster recovery) |

---

## Step-by-Step Migration Process

### Step 1: Replicate Existing Data to the Destination Tier

Before changing the application's primary target, ensure all existing data is copied over to the destination tier.

#### Method A: Using Built-in Backup CronJob (Recommended)

The `s3-bucket` subchart supports replication between tiers via `rclone`. Temporarily enable a backup to your intended destination in `clusters/cl01tl/helm/<app>/values.yaml`:

```yaml
s3-bucket:
  enabled: true
  bucketName: "my-app-assets"
  target: "b"                  # Current primary target
  backups:
    a:                         # Target to migrate to
      enabled: true
      schedule: "0 3 * * *"
    d:
      enabled: true            # Offsite DR
```

Once merged or deployed:
1. OpenTofu provisions the destination bucket on Tier A (`a_ps02sn`).
2. An `ExternalSecret` and `CronJob` (`<app>-s3-bucket-a`) are created in the application namespace.
3. Trigger an immediate one-off sync job:
   ```bash
   kubectl create job --from=cronjob/<app>-s3-bucket-a <app>-s3-bucket-a-migrate -n <app-namespace>
   ```
4. Check the sync progress and logs:
   ```bash
   kubectl logs -f job/<app>-s3-bucket-a-migrate -n <app-namespace>
   ```

#### Method B: Ad-hoc S3 / Rclone Sync

Alternatively, run a one-off `rclone` or `aws s3 sync` container or command directly between the source and destination credentials:

```bash
rclone sync "src:<bucket-name>" "dest:<bucket-name>" \
  --progress \
  --fast-list \
  --transfers 8
```

---

### Step 2: Swap the `target` in `values.yaml`

Once the initial sync is complete, update `values.yaml` to point the application to the new target tier:

```yaml
s3-bucket:
  enabled: true
  bucketName: "my-app-assets"
  target: "a"                  # <-- Swapped from b to a
  backups:
    # Disable the temporary backup to Tier A (since it is now the primary target)
    a:
      enabled: false
    # Keep offsite DR backup active
    d:
      enabled: true
      schedule: "0 2 * * *"
```

> [!TIP]
> Run a final delta sync (Method A or B) right before merging to capture any new objects written by users while the migration was being prepared.

---

### Step 3: CI/CD Execution (OpenTofu & ExternalSecrets)

On commit and PR merge:

1. **OpenTofu**:
   - Reads `target: a` for the app.
   - Ensures the bucket, access key, and bucket-key bindings exist on Tier A.
   - Updates the OpenBao secret at `/garage/home-infra/<bucket-name>` with the Tier A credentials.
2. **ExternalSecrets**:
   - Automatically detects the updated credentials in OpenBao.
   - Re-generates `<app>-assets-secret` in Kubernetes with the new `endpoint`, `AWS_ACCESS_KEY_ID`, and `AWS_SECRET_ACCESS_KEY`.

---

### Step 4: Restart the Application & Verify

1. Restart the application deployment to load the new credentials and endpoint:
   ```bash
   kubectl rollout restart deployment <app-name> -n <app-namespace>
   ```
2. Verify the application pod is healthy:
   ```bash
   kubectl get pods -n <app-namespace>
   ```
3. Test read and write operations:
   - Check existing images, attachments, or resumes load without broken links.
   - Upload a new file through the application UI to confirm write access to the new tier.

---

### Step 5: Decommissioning Legacy Operator CRDs (If Applicable)

If the bucket was previously managed by `garage-operator` Custom Resources (`GarageBucket`), the CR might become stuck in `Deleting` with a `vgaragebucket.kb.io` webhook error:

```text
admission webhook "vgaragebucket.kb.io" denied the request: cross-namespace reference from GarageBucket ... is not permitted
```

To cleanly remove the stuck Custom Resource without affecting the underlying data in Garage:

```bash
kubectl patch garagebucket -n <app-namespace> <bucket-name> --type=merge -p '{"metadata":{"finalizers":null}}'
```

---

### Step 6: Decommission Old Bucket

Once you have verified the application operates normally for a retention period:
1. Delete the old bucket from the previous Garage tier or allow it to be cleaned up.
2. Ensure only the desired primary tier and active backups (e.g., Tier D Backblaze) remain in OpenTofu state.
