---
title: Gitea
description: >-
    Git with a cup of tea! Painless self-hosted all-in-one software development service, including Git hosting, code review, team collaboration, package registry and CI/CD
icon: simple/gitea
---

<h1 align="center">Gitea</h1>

<figure markdown="span">
  ![Gitea](/images/logos/gitea.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Git with a cup of tea! Painless self-hosted all-in-one software development service, including Git hosting, code review, team collaboration, package registry and CI/CD.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyetklktmo0d?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://gitea.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://gitea.alexlebens.dev" class="md-button md-button--app">Gitea</a>
  <a href="https://gitea.alexlebens.dev/explore/repos" class="md-button md-button--app">Gitea</a>
</div>

</br>

!!! warning "Deprecated: superseded by GitLab"

    Gitea has been superseded by [GitLab](gitlab.md) (`https://gitlab.alexlebens.dev`, group `homelab`) as the homelab forge. All Gitea workloads (`gitea`, `gitea-runner`, `anubis`, `gitea-mcp`, `cloudflared`, `valkey-*`, `meilisearch`) are scaled down to 0, CronJobs and scheduled Postgres backups are suspended, and `gitea-postgres-cluster` is hibernated (`cnpg.io/hibernation: "on"`). PVCs, the Garage S3 bucket `gitea-assets`, and VolSync/Barman backups are retained temporarily for rollback. ArgoCD, Kargo, Pipedash, and Homepage no longer integrate with it, and its Homepage tile is disabled. The sections below describe the legacy configuration.

!!! note "Tracking With Rybbit"

    This collects analytics and sent to Rybbit at [rybbit.alexlebens.dev](https://rybbit.alexlebens.dev/)

## Notes

### Primary Code Hosting & Multi-Tier Replication

Gitea serves as the primary code forge and version control system across the homelab infrastructure. To safeguard against hardware failure and data loss, repositories are configured with continuous push mirroring across two distinct tiers:

- **Local Storage Appliance (PiBox)**: On-premises mirror providing rapid recovery without external internet dependence.
- **GitHub**: Off-premises mirror providing an external secondary backup and disaster recovery layer.

### Continuous Integration & CI/CD Pipelines

The cluster runs dedicated Gitea Actions runners (`act_runner`) deployed as a StatefulSet:

- **Docker-in-Docker Execution**: Pipelines run containerized workloads using DinD (`docker:dind`), providing consistent build environments without socket-mounting the Kubernetes host.
- **Runner Scaling & Placement**: Deployed with 7 replicas spread across the cluster—1 per control-plane node and 2 per worker node via pod anti-affinity and worker node preference. Both `runner` and `dind` containers are CPU-capped, with runner scratch volumes backed by `ceph-block`.
- **Automated Workflows**: Powers all CI/CD pipelines including linting, Helm chart and manifest rendering tests, container image builds/releases, and automated security scans. See the [Workflows Documentation](../../Infrastructure/Configuration/workflows.md) for full pipeline specs.
- **Secret Integration**: Workflows authenticate to OpenBao via projected Kubernetes ServiceAccount tokens (`audience: openbao`) to dynamically retrieve build secrets and credentials without static token injection.
- **S3 Actions Cache & Pruning**: Runners store Actions caches in `gitea-assets/actions-cache` on [`garage-b`](garage-b.md). Because `gitea-runner` disables built-in eviction when `cache.s3` is enabled and Garage does not support S3 lifecycle rules, the `gitea-actions-cache-prune` CronJob runs daily (`0 3 * * *` America/Chicago) to delete cache entries whose metadata `usedAt` is older than 7 days along with orphaned blobs.

### GitOps Core & Cluster Criticality

Gitea is one of the most critical foundational control plane services in the cluster:

- Houses all GitOps source-of-truth repositories consumed by ArgoCD for continuous reconciliation.
- An outage in Gitea prevents manifest updates, cluster synchronization, automated backup schedule reconciliations, and CI/CD pipelines.

### Web Bot Protection & Anubis Firewall

Public web traffic targeting `gitea.alexlebens.dev` is protected against automated AI scrapers and aggressive crawlers by [Anubis](https://github.com/TecharoHQ/anubis):

- **Proof-of-Work Challenges**: Enforces client-side cryptographic challenges for browser visits without external CAPTCHA dependencies.
- **Single-Replica State Persistence**: Runs with `replicas: 1` using in-memory state to prevent cross-replica challenge validation desynchronization (`store: key not found`).
- **Smart Git & API Passthrough**: Configured via `anubis-policy` ConfigMap (`/config/botPolicies.yaml`) to explicitly bypass Proof-of-Work checks for non-browser automation clients:
    - Git HTTP endpoints: `.*(\.git/|/info/refs|/git-upload-pack|/git-receive-pack).*`
    - Gitea REST APIs: `^/api/.*`
    - Standard Git clients: `(data)/clients/git.yaml`
    - Well-known discovery: `^/.well-known/.*`

### Tri-State Disaster Recovery & Point-in-Time Consistency

Disaster recovery for Gitea is uniquely complex due to its tri-state distributed storage model:

1. **Relational Database**: PostgreSQL cluster managed via CloudNativePG 18 with Barman WAL archiving and base backups to S3.
2. **Object Storage**: S3 bucket (`gitea-assets`) hosted on dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md)) for LFS files, attachments, avatars, and release artifacts.
3. **Shared File System**: Shared repositories and application state stored on CephFS (`ceph-filesystem`) backed by VolSync Restic snapshots (`volsync-target-storage`).

> [!WARNING]
> Because repository references in the database, Git objects on CephFS, and attachment pointers in S3 must match exactly, restoring from uncoordinated snapshots causes relational and blob drift. To ensure snapshot alignment, all scheduled backups (VolSync and Barman) are synchronized to execute at `00:00 UTC` daily.

## Deployed Resources

| Component              | Details                                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `1.3 cores` CPU / `3.7Gi` Memory                                                                          |
| **Storage Requested**  | 70Gi Total &mdash; `5Gi` (ceph-block), `40Gi` (ceph-filesystem), `10Gi` (default), `15Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`gitea.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`)                 |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                  |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                                         |

## Schedules & Backups

| Job Type          | Schedule      |
| ----------------- | ------------- |
| Gitea Tasks       | `0 */6 * * *` |
| Gitea Tasks       | `0 3 * * *`   |
| Postgres Backups  | `0 0 0 * * *` |
| S3 Bucket Backups | `0 0 * * *`   |
| S3 Bucket Backups | `0 0 * * 0`   |
| VolSync Backups   | `0 0 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `28.5.0`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/gitea)
- **App Sources:**
    - [github.com/go-gitea/gitea](https://github.com/go-gitea/gitea)
    - [github.com/renovatebot/renovate](https://github.com/renovatebot/renovate)
    - [github.com/TecharoHQ/anubis](https://github.com/TecharoHQ/anubis)
    - [gitea.com/gitea/gitea-mcp](https://gitea.com/gitea/gitea-mcp)
    - [hub.docker.com/r/gitea/gitea](https://hub.docker.com/r/gitea/gitea)
    - [hub.docker.com/r/gitea/runner](https://hub.docker.com/r/gitea/runner)
    - [hub.docker.com/_/docker](https://hub.docker.com/_/docker)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/techarohq/anubis/pkgs/container/anubis](https://github.com/techarohq/anubis/pkgs/container/anubis)
    - [hub.docker.com/r/gitea/gitea-mcp-server/tags](https://hub.docker.com/r/gitea/gitea-mcp-server/tags)
    - [gitea.com/gitea/helm-chart](https://gitea.com/gitea/helm-chart)
    - [gitea.com/gitea/helm-actions](https://gitea.com/gitea/helm-actions)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
