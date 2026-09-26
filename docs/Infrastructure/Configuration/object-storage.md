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
        ClB["Tier B: b_cl01tl\nTalos K8s 3-Node Cluster\nhttp://garage-cluster-b.garage-operator:3900"]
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

| Tier | Full Identifier | Shorthand | Role | Workload Types | Examples |
|---|---|---|---|---|---|
| **A** | `a_ps02sn` | `a` | **Heavy Data Stores & Bulk Backups** | High-capacity, continuous streaming, heavy disk I/O, cluster backups | `volsync-backups`, `postgres-backups`, `mariadb-backups`, `loki-data`, `prometheus-data` / `thanos` |
| **B** | `b_cl01tl` | `b` | **Lightweight Application Assets** | In-cluster, low-latency, small individual object storage, user avatars, markdown assets | `reactive-resume-assets`, `memos-assets`, `librechat-assets`, `donetick-assets`, `karakeep-assets`, `pocket-id-assets`, `web-assets` |
| **C** | `c_ps10rp` | `c` | **Secondary On-Prem Target** | Distributed on-prem replica, secondary node | Secondary mirrors, isolated off-cluster staging |
| **D** | `d_cs01bb` | `d` | **Cloud DR Storage** | Offsite cloud replica, disaster recovery, long-term retention | Offsite encrypted copies of all app assets |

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
  bucketName: "my-app-assets"
  target: "b" # Single-letter "b" or full "b_cl01tl"
  website:
    enabled: false
  cors:
    enabled: true
    allowedOrigins: ["https://alexlebens.dev"]
  backups:
    d: # Single-letter "d" or full "d_cs01bb"
      enabled: true
      schedule: "0 2 * * *"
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
- **Pull Requests (`tofu-plan.yaml`)**: Runs `tofu plan -lock=false` and automatically posts an advisory markdown diff comment to the PR with collapsible details and status badges.
- **Merge to Main (`tofu-buckets.yaml`)**: Executes `tofu apply -auto-approve` upon merging to provision buckets, configure CORS/website settings, and synchronize credentials into OpenBao.

---

### Secrets Management with OpenBao

OpenTofu writes generated S3 credentials directly to OpenBao (Vault KV v2):

- **Tier A Credentials (`a_ps02sn`)**: Stored at `/garage/home-infra/<bucket-name>`.
- **Tier B Credentials (`b_cl01tl`)**: Stored at `/garage/home-infra/<bucket-name>`.
- **Tier C Credentials (`c_ps10rp`)**: Stored at `/garage/home-infra/<bucket-name>`.
- **Tier D Credentials (`d_cs01bb`)**: Stored at `/backblaze/home-infra/<bucket-name>`.

Inside Kubernetes, the `s3-bucket` subchart renders an `ExternalSecret` that connects to the cluster secret store `openbao`. The rendered Kubernetes Secret automatically provides both uppercase and kebab-case environment variables:

| Secret Key | Description | Example Value |
|---|---|---|
| `AWS_ACCESS_KEY_ID` / `access-key-id` | S3 Access Key ID | `GK2c0630ba0e4e1ddc6a333133` |
| `AWS_SECRET_ACCESS_KEY` / `secret-access-key` | S3 Secret Access Key | `****************` |
| `AWS_REGION` / `region` | S3 Region Identifier | `garage` / `us-east-005` |
| `endpoint` | Cluster-internal S3 Endpoint | `http://garage-cluster-b.garage-operator:3900` |

---

### Backup Replication & Disaster Recovery

Disaster recovery is decoupled from the storage daemons and handled via scheduled `CronJob` pods running `rclone`:

1. **Source & Destination Secrets**: The `CronJob` mounts both the source S3 credentials and destination credentials via `ExternalSecret`.
2. **Scheduled Sync**: Replicates objects incrementally from primary storage (`src:<bucket>`) to destination (`dest:<bucket>`).
3. **Automated Pruning**: Optional retention rules run `rclone delete --min-age <duration>` to clean up old offsite archives.
4. **Monitoring & Alerts**: Results (bytes transferred, error logs) are automatically dispatched to the internal `ntfy` topic (`rclone`).
