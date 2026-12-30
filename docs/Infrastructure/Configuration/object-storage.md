---
title: Object Storage Architecture
description: Unified S3 Object Storage topology, storage tiering, OpenTofu GitOps control plane, and OpenBao secret management
icon: material/database-outline
---

<h1 align="center">Object Storage Architecture</h1>

</br>

### Overview & Topology

Object storage across the homelab infrastructure is unified into a standardized multi-tier architecture designed to isolate heavy I/O workloads from latency-sensitive application traffic. Each tier is named with a letter prefix and location/host identifier:

1. **Tier A (`a_ps02sn` / `a`)**: Primary on-premise bulk S3 storage powered by native Garage v2 running directly on DSM (`ps02sn`). Backed by Synology SHR-1 disk pools.
2. **Tier B (`b_cl01tl` / `b`)**: In-cluster Kubernetes 5-node Garage cluster running across Talos nodes in `cl01tl`. Backed by TopoLVM NVMe `local-storage` for ultra-low latency.
3. **Tier C (`c_ps10rp` / `c`)**: Secondary on-premise storage powered by Garage v2 on Raspberry Pi (`ps10rp`).
4. **Tier D (`d_cs01bb` / `d`)**: Offsite Disaster Recovery cloud storage in Backblaze B2 (`cs01bb`, region `us-east-005`).

```mermaid
flowchart TD
    subgraph Clients["Applications & Workloads"]
        HeavyApps["Heavy Storage Clients\n(Volsync, Thanos, Loki, PostgreSQL)"]
        LightApps["Lightweight App Clients\n(Reactive Resume, Memos, LibreChat)"]
    end

    subgraph Tiers["Storage Tiers"]
        SynA["Tier A: a_ps02sn\nSynology RS2418RP+\nhttp://synology.alexlebens.dev:3900"]
        ClB["Tier B: b_cl01tl\nTalos K8s 3-Node Cluster\nhttp://cluster-b.garage-b:3900"]
        PiC["Tier C: c_ps10rp\nRaspberry Pi Storage Node\nhttp://ps10rp.alexlebens.dev:3900"]
        B2["Tier D: d_cs01bb\nCloud DR Backblaze B2\nus-east-005"]
    end

    HeavyApps -->|High Throughput / Bulk I/O| SynA
    LightApps -->|Low Latency / Single-Digit ms| ClB
    SynA -.->|Scheduled rclone sync| B2
    ClB -.->|Scheduled rclone sync| B2
    SynA -.->|Secondary sync| PiC
```

---

### Storage Tiering & Naming Convention

Storage targets and backup destinations support **both single-letter shorthands and full location identifiers interchangeably**:

| Tier  | Full Identifier | Shorthand | Role                                 | Workload Types                                                                          | Examples                                                                                                                             |
| ----- | --------------- | --------- | ------------------------------------ | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| **A** | `a_ps02sn`      | `a`       | **Heavy Data Stores & Bulk Backups** | High-capacity, continuous streaming, heavy disk I/O, cluster backups                    | `volsync-backups`, `postgres-backups`, `mariadb-backups`, `loki-data`, `prometheus-data` / `thanos`                                  |
| **B** | `b_cl01tl`      | `b`       | **Lightweight Application Assets**   | In-cluster, low-latency, small individual object storage, user avatars, markdown assets | `reactive-resume-assets`, `memos-assets`, `librechat-assets`, `donetick-assets`, `karakeep-assets`, `pocket-id-assets`, `web-assets` |
| **C** | `c_ps10rp`      | `c`       | **Secondary On-Prem Target**         | Distributed on-prem replica, secondary node                                             | Secondary mirrors, isolated off-cluster staging                                                                                      |
| **D** | `d_cs01bb`      | `d`       | **Cloud DR Storage**                 | Offsite cloud replica, disaster recovery, long-term retention                           | Offsite encrypted copies of all app assets                                                                                           |

> [!NOTE]
> **Underscores & RFC 1123 DNS Compliance:**
> Underscores are valid in YAML keys and Terraform HCL identifiers (`a_ps02sn`, `d_cs01bb`), but **strictly forbidden in Kubernetes resource names** (`metadata.name`).
> In Helm charts and application `values.yaml`, single-letter shorthands (`target: b`, `backups: d: ...`) are preferred for concise configuration. When full underscore names are used, the Helm templates automatically sanitize underscores to hyphens (`| replace "_" "-"`) to guarantee strict RFC 1123 compliance.

> [!TIP]
> **Why Tier Separation Matters:**
> Interactive web apps (like Reactive Resume and Memos) perform S3 healthchecks and avatar fetches on page load. Serving these from the in-cluster `b` tier ensures sub-10ms response times without interference from background backup streaming on the NAS.

---

### GitOps Control Plane (OpenTofu & GitLab CI)

Bucket provisioning, S3 API permissions, CORS rules, and static website hosting are declared in code and managed through OpenTofu running in GitLab CI.

#### 1. Automatic Discovery

OpenTofu automatically inspects all application Helm charts in `clusters/cl01tl/helm/*/values.yaml`. When an application specifies `s3-bucket.enabled: true`, OpenTofu provisions the required resources without requiring manual registry entries:

```yaml
# clusters/cl01tl/helm/<app>/values.yaml
s3-bucket:
    enabled: true
    bucketName: 'my-app-assets'
    target: 'b' # Single-letter "b" or full "b_cl01tl"
    website:
        enabled: false
    cors:
        enabled: true
        allowedOrigins: ['https://alexlebens.dev']
    backups:
        d: # Single-letter "d" or full "d_cs01bb"
            enabled: true
            schedule: '0 2 * * *'
```

#### 2. GitLab State Backend

OpenTofu state is hosted in GitLab's built-in HTTP Terraform state backend on the `infrastructure` project (`homelab/infrastructure`, project ID `44`):

```hcl
terraform {
  backend "http" {
    address        = "https://gitlab.alexlebens.dev/api/v4/projects/44/terraform/state/s3-buckets"
    lock_address   = "https://gitlab.alexlebens.dev/api/v4/projects/44/terraform/state/s3-buckets/lock"
    unlock_address = "https://gitlab.alexlebens.dev/api/v4/projects/44/terraform/state/s3-buckets/lock"
  }
}
```

In CI the backend authenticates with `TF_HTTP_USERNAME=gitlab-ci-token` and `TF_HTTP_PASSWORD=$CI_JOB_TOKEN`.

#### 3. Continuous Delivery Workflows

- **Merge Requests (`tofu-buckets-plan`)**: Runs `mise run tofu:plan --dir tofu/buckets` in the merge request pipeline to show the planned bucket changes.
- **Merge to Main (`tofu-buckets-apply`)**: Executes `tofu apply -auto-approve` upon merging to provision buckets, configure CORS/website settings, and synchronize credentials into OpenBao.

#### 4. Dynamic OpenBao Bootstrap & Zero CI Secrets

OpenTofu does not rely on static credentials or static project secrets in GitLab. Instead, CI authenticates to OpenBao via `mise run tofu:fetch-secrets` (`.mise/tasks/tofu/fetch-secrets`) and OpenTofu reads its own secrets directly through the `vault` provider:

1. **ServiceAccount Token Authentication**:
   The GitLab CI job requests an ID token (`OPENBAO_ID_TOKEN`, audience `https://bao.alexlebens.dev`) and authenticates to OpenBao via JWT auth with the `gitlab-infrastructure` role. If no ID token is available, the script falls back to Kubernetes auth with the runner's projected ServiceAccount token and the `gitlab-runner` role. It exports `TF_VAR_openbao_token`. The OpenBao endpoint comes from the `BAO_URL` CI/CD variable (`OPENBAO_ADDR` / `TF_VAR_openbao_address`).
2. **In-Tofu Secret Reads (`tofu/buckets/secrets.tf`)**:
    - `<id>/garage/token` (`admin`) &rarr; Garage admin API tokens for Tiers A–C (`ps02sn`, `cl01tl`, `ps10rp`)
    - `cs01bb/s3/keys/admin` (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`) &rarr; ephemeral Backblaze B2 credentials
    - `volsync/restic/<id>` (`RESTIC_PASSWORD`) &rarr; per-tier VolSync restic passwords
3. **Endpoints as Code (`tofu/buckets/locals.tf`)**:
   All tier endpoints and Garage admin API addresses are declared in `local.s3_tiers` and published to OpenBao under `s3/<tier>/config` so consumers (apps via ESO, `rclone`, other OpenTofu stacks) only need the tier letter.

#### 5. Plugin Caching

- **Plugin Directory Caching**: The CI variables set `TF_PLUGIN_CACHE_DIR="$CI_PROJECT_DIR/.cache/tofu-plugins"`, which is persisted by the GitLab CI cache. Jobs ensure the directory exists (`mkdir -p "${TF_PLUGIN_CACHE_DIR}"`) before running `tofu init` so cached providers are reused across pipelines without re-downloading.

---

### Minimal "Just Works" Application Setup

For any standard application requiring S3 object storage, configuration in `values.yaml` is completely turnkey:

```yaml
# clusters/cl01tl/helm/<app>/values.yaml
s3-bucket:
    enabled: true
```

With this minimal two-line declaration, the GitOps control plane and Helm charts handle the rest automatically:

1. **Target Selection**: Defaults to Tier B (`b_cl01tl` in-cluster NVMe Garage storage) for lowest latency.
2. **Bucket Naming**: Automatically infers the bucket name from the Helm release name (e.g., `reactive-resume-assets`).
3. **Key Provisioning**: Generates a dedicated S3 access key pair.
4. **Permissions Binding**: Binds `read`, `write`, and `owner` permissions on the bucket exclusively to that key.
5. **OpenBao Secrets**: Programmatically stores credentials under `s3/<tier>/keys/<bucket>` (e.g., `s3/b/keys/<bucket>`) and tier discovery settings under `s3/<tier>/config`.
6. **Kubernetes Injection**: The `s3-bucket` subchart renders an `ExternalSecret` that materializes a Kubernetes Secret named `<bucket-name>-secret`, ready for pod mounting.

---

### Secrets Management with OpenBao

OpenTofu manages a unified tier-based S3 service registry under `s3/<tier>/` (`a`, `b`, `c`, `d`), fed by a small set of manually stored control-plane bootstrap secrets.

#### 1. Tier-Based Registry Paths (`s3/<tier>/`)

| Path                      | Purpose                                                   | Key Attributes                                                            |
| ------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------- |
| `s3/<tier>/config`        | Common external S3 endpoint and client settings (`a`–`d`) | `ENDPOINT`, `REGION`, `AWS_REGION`, `PATH_STYLE`                          |
| `s3/<tier>/keys/<bucket>` | Per-bucket credentials (`a`–`d`, no `ENDPOINT`)           | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |
| `s3/<tier>/keys/admin`    | Tier instance admin key (`a`–`d`)                         | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `s3/<tier>/keys/read`     | Tier instance read/metrics key (`a`–`d`)                  | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `s3/<tier>/token/admin`   | Garage admin API token (`a`–`c`)                          | `ADMIN_TOKEN`                                                             |

#### 2. Control-Plane Bootstrap Inputs (Read by OpenTofu)

| Path                   | Purpose                                                              | Key Attributes                               |
| ---------------------- | -------------------------------------------------------------------- | -------------------------------------------- |
| `<id>/garage/token`    | Garage admin, metrics, and RPC tokens (`ps02sn`, `cl01tl`, `ps10rp`) | `admin`, `metric`, `rpc`                     |
| `cs01bb/s3/keys/admin` | Backblaze B2 Tier D master key (authenticates `b2` provider)         | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` |
| `volsync/restic/<id>`  | Per-tier VolSync restic password input                               | `RESTIC_PASSWORD`                            |

> [!NOTE]
> Every bucket secret under `s3/<tier>/keys/<bucket>` includes `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_REGION` (plus `RESTIC_PASSWORD` for VolSync buckets). Instance keys under `s3/<tier>/keys/{admin,read}` also include `ACCESS_KEY_ID` and `ACCESS_SECRET_KEY` aliases for client compatibility.

#### 3. Kubernetes Secret Injection

Inside Kubernetes, the `s3-bucket` subchart renders an `ExternalSecret` that connects to the cluster secret store `openbao`. The rendered Kubernetes Secret provides both standard uppercase and kebab-case environment variables:

| Secret Key                                    | Description          | Example Value                 |
| --------------------------------------------- | -------------------- | ----------------------------- |
| `AWS_ACCESS_KEY_ID` / `access-key-id`         | S3 Access Key ID     | `GK2c0630ba0e4e1ddc6a333133`  |
| `AWS_SECRET_ACCESS_KEY` / `secret-access-key` | S3 Secret Access Key | `****************`            |
| `AWS_REGION` / `region`                       | S3 Region Identifier | `garage` / `us-east-005`      |
| `ENDPOINT` / `endpoint`                       | S3 Service Endpoint  | `https://b.s3.alexlebens.dev` |
| `PATH_STYLE` / `path-style`                   | Force Path-Style S3  | `true` / `false`              |

---

### Backup Replication & Disaster Recovery

Disaster recovery is decoupled from the storage daemons and handled via `CronJob` and `Job` pods running `rclone`:

1. **Source & Destination Secrets**: The backup pod mounts both the source S3 credentials and destination credentials via `ExternalSecret`.
2. **Scheduled Sync**: Replicates objects incrementally from primary storage (`src:<bucket>`) to destination (`dest:<bucket>`).
3. **Immediate Backup Option (`immediate: true`)**:
   In addition to regular cron schedules, setting `immediate: true` under `s3-bucket.backups.<tier>` or `s3-bucket.backupConfig` deploys a Kubernetes `Job` annotated with `helm.sh/hook: post-install,post-upgrade` and `ttlSecondsAfterFinished: 300`. This triggers an instant backup sync whenever the chart is installed or upgraded, ensuring new or updated buckets have immediate disaster recovery replication without waiting for the nightly cron schedule.
4. **Automated Schedule Rebalancing**:
   Backup schedules are automatically balanced across clusters using `mise run app:rebalance-backups` (`.mise/tasks/app/rebalance-backups`):
    - **On-Prem S3 Backups (Tiers A/B/C)**: Scheduled at `03:00 UTC` (`09:00 PM CST`), staggered by 5 minutes.
    - **Cloud DR S3 Backups (Tier D Backblaze B2)**: Scheduled at `02:00 UTC` (`08:00 PM CST`), staggered by 5 minutes.
    - S3 backup windows are cleanly separated from database backups (01:00 UTC) and VolSync storage snapshots (00:00 UTC).
5. **Schedule Documentation Sync**:
   The centralized backup matrix in documentation is automatically kept up to date using `mise run sync:schedules` (`.mise/tasks/sync/schedules`), which discovers `s3-bucket` targets and indexes them by storage tier.
6. **Automated Pruning**: Optional retention rules run `rclone delete --min-age <duration>` to clean up old offsite archives.
7. **Monitoring & Alerts**: Results (bytes transferred, error logs) are automatically dispatched to the internal `ntfy` topic (`rclone`).
