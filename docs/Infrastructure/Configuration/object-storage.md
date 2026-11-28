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
2. **Tier B (`b_cl01tl` / `b`)**: In-cluster Kubernetes 3-node Garage cluster running across Talos worker nodes in `cl01tl`. Backed by local SSD storage for ultra-low latency.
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

### GitOps Control Plane (OpenTofu & Gitea Actions)

Bucket provisioning, S3 API permissions, CORS rules, and static website hosting are declared in code and managed through OpenTofu running in Gitea Actions.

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

#### 2. Gitea State Backend

OpenTofu state is securely hosted directly in Gitea's built-in HTTP Terraform state backend:

```hcl
terraform {
  backend "http" {
    address  = "https://gitea.alexlebens.dev/api/packages/alexlebens/terraform/state/s3-buckets"
    username = "alexlebens"
  }
}
```

#### 3. Continuous Delivery Workflows

- **Pull Requests (`tofu-buckets-plan.yaml`)**: Runs `tofu plan -lock=false` and automatically posts an advisory markdown diff comment to the PR with collapsible details and status badges.
- **Merge to Main (`tofu-buckets-apply.yaml`)**: Executes `tofu apply -auto-approve` upon merging to provision buckets, configure CORS/website settings, and synchronize credentials into OpenBao.

#### 4. Dynamic OpenBao Bootstrap & Zero CI Secrets

OpenTofu does not rely on static credentials or static repository secrets in Gitea. Instead, CI authenticates to OpenBao via `mise run tofu:fetch-secrets` (`.mise/tasks/tofu/fetch-secrets`) and OpenTofu reads its own secrets directly through the `vault` provider:

1. **ServiceAccount Token Authentication**:
   The Gitea runner authenticates to OpenBao via `auth/kubernetes/login` using its in-cluster projected ServiceAccount token (`/var/run/secrets/kubernetes.io/serviceaccount/token`) and the `gitea-runner` role, exporting `TF_VAR_openbao_token`. The OpenBao endpoint comes from the Gitea Actions variable `vars.BAO_URL` (`OPENBAO_ADDR` / `TF_VAR_openbao_address`).
2. **In-Tofu Secret Reads (`tofu/buckets/secrets.tf`)**:
    - `<id>/garage/token` (`admin`) &rarr; Garage admin API tokens for Tiers A–C (`ps02sn`, `cl01tl`, `ps10rp`)
    - `cs01bb/s3/keys/admin` (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`) &rarr; ephemeral Backblaze B2 credentials
    - `volsync/restic/<id>` (`RESTIC_PASSWORD`) &rarr; per-tier VolSync restic passwords
3. **Endpoints as Code (`tofu/buckets/locals.tf`)**:
   All tier endpoints and Garage admin API addresses are declared in `local.s3_tiers` and published to OpenBao under `s3/<tier>/config` so consumers (apps via ESO, `rclone`, other OpenTofu stacks) only need the tier letter.

#### 5. Fail-Fast Pipeline & Plugin Caching

- **Fail-Fast Ordering**: Secrets are retrieved immediately after the checkout step, ensuring that invalid auth or network issues fail within seconds before any tool installations or setups run.
- **Plugin Directory Caching**: The runner image sets `TF_PLUGIN_CACHE_DIR="/root/.cache/opentofu"` backed by the persistent `/cache/tofu` runner cache volume, and workflows ensure the directory exists (`mkdir -p "${TF_PLUGIN_CACHE_DIR}"`) before running `tofu init` so cached providers are reused across CI runs without re-downloading.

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
5. **OpenBao Secrets**: Programmatically stores credentials under `/<id>/<service>/keys/<bucket>` (e.g., `cl01tl/garage/keys/<bucket>`).
6. **Kubernetes Injection**: The `s3-bucket` subchart renders an `ExternalSecret` that materializes a Kubernetes Secret named `<bucket-name>-secret`, ready for pod mounting.

---

### Secrets Management with OpenBao

OpenTofu publishes a tier-based S3 service registry under `s3/<tier>/` (`a`, `b`, `c`, `d`) alongside the legacy `/<id>/<service>/...` paths (retained for backward compatibility during migration).

#### 1. Tier-Based Registry Paths (`s3/<tier>/`)

| Path                         | Purpose                                                    | Key Attributes                                                            |
| ---------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------- |
| `s3/<tier>/config`           | Common external S3 endpoint and client settings (`a`–`d`)  | `ENDPOINT`, `REGION`, `AWS_REGION`, `PATH_STYLE`                          |
| `s3/<tier>/keys/<bucket>`    | Per-bucket credentials (`a`–`d`, no `ENDPOINT`)            | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |
| `s3/<tier>/keys/admin`       | Tier instance admin key (`a`–`c`)                          | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `s3/<tier>/keys/read`        | Tier instance read/metrics key (`a`–`c`)                   | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `s3/<tier>/token/admin`      | Garage admin API token (`a`–`c`)                           | `ADMIN_TOKEN`                                                             |
| `volsync/restic/<id>`        | Per-tier VolSync restic password input (read by OpenTofu)  | `RESTIC_PASSWORD`                                                         |

#### 2. Legacy Paths (`/<id>/<service>/`)

| Path                          | Purpose                                           | Key Attributes                                                            |
| ----------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------- |
| `ps02sn/garage/config`        | Synology NAS S3 service configuration             | `ENDPOINT`                                                                |
| `ps02sn/garage/token`         | Synology NAS admin & telemetry tokens             | `admin`, `metric`, `rpc`                                                  |
| `ps02sn/garage/keys/admin`    | Synology NAS Tier A instance admin key            | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `ps02sn/garage/keys/read`     | Synology NAS Tier A instance read/metrics key     | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `ps02sn/garage/keys/<bucket>` | Synology NAS Tier A bucket credentials            | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |
| `cl01tl/garage/config`        | In-Cluster Talos S3 service configuration         | `ENDPOINT`                                                                |
| `cl01tl/garage/token`         | In-Cluster Talos admin & telemetry tokens         | `admin`, `metric`, `rpc`                                                  |
| `cl01tl/garage/keys/admin`    | In-Cluster Talos Tier B instance admin key        | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `cl01tl/garage/keys/read`     | In-Cluster Talos Tier B instance read/metrics key | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `cl01tl/garage/keys/<bucket>` | In-Cluster Talos Tier B bucket credentials        | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |
| `ps10rp/garage/keys/admin`    | Raspberry Pi Tier C instance admin key            | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `ps10rp/garage/keys/read`     | Raspberry Pi Tier C instance read/metrics key     | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`                |
| `ps10rp/garage/keys/<bucket>` | Raspberry Pi Tier C bucket credentials            | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |
| `cs01bb/s3/config`            | Backblaze B2 Tier D service configuration         | `ENDPOINT`                                                                |
| `cs01bb/s3/keys/master`       | Backblaze B2 Tier D master management key         | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`                              |
| `cs01bb/s3/keys/<bucket>`     | Backblaze B2 Tier D replica credentials           | `BUCKET_NAME`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` |

> [!NOTE]
> Every bucket secret under `/<id>/<service>/keys/<bucket>` explicitly includes `BUCKET_NAME` along with S3 credentials and region, as well as alias keys (`ACCESS_KEY_ID`, `ACCESS_SECRET_KEY`) to ensure compatibility with varied client libraries.

#### 3. Kubernetes Secret Injection

Inside Kubernetes, the `s3-bucket` subchart renders an `ExternalSecret` that connects to the cluster secret store `openbao`. The rendered Kubernetes Secret provides both standard uppercase and kebab-case environment variables:

| Secret Key                                    | Description                  | Example Value                    |
| --------------------------------------------- | ---------------------------- | -------------------------------- |
| `AWS_ACCESS_KEY_ID` / `access-key-id`         | S3 Access Key ID             | `GK2c0630ba0e4e1ddc6a333133`     |
| `AWS_SECRET_ACCESS_KEY` / `secret-access-key` | S3 Secret Access Key         | `****************`               |
| `AWS_REGION` / `region`                       | S3 Region Identifier         | `garage` / `us-east-005`         |
| `endpoint`                                    | Cluster-internal S3 Endpoint | `http://cluster-b.garage-b:3900` |
| `bucket-name` / `BUCKET_NAME`                 | S3 Bucket Name               | `my-app-assets`                  |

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
