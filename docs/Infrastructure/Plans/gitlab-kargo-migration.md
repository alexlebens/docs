---
title: GitLab & Kargo Migration Plan
description: Architecture and phased migration plan for moving from Gitea to HA GitLab CE with Kargo-driven ArgoCD rendering and replacing Matrix Synapse with Tuwunel on cl01tl
icon: simple/gitlab
---

<h1 align="center">GitLab &amp; Kargo Migration Plan</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Phased roadmap for adopting Kargo, migrating from Gitea to HA GitLab CE on a 5-NUC cluster, and replacing Matrix Synapse with Tuwunel.</figcaption>
</figure>

</br>

## Overview & Sequencing

This plan documents the architectural evaluation and migration path for three related platform upgrades on `cl01tl`:

1. **Adopt Kargo for Helm rendering & promotion** into [Argo CD](../../Applications/cl01tl/argocd.md) (eliminating custom manifest-rendering CI workflows).
2. **Migrate from [Gitea](../../Applications/cl01tl/gitea.md) to HA GitLab CE** targeting the planned **5-NUC cluster** (2× 64 GB workers + 3× 32 GB control/workload nodes = 224 GB RAM; see [Critical Service High Availability](worker-node-ha.md)).
3. **Replace [Matrix Synapse](../../Applications/cl01tl/matrix-synapse.md) with Tuwunel** while preserving `mautrix-discord`, `mautrix-whatsapp`, and `matrix-hookshot` for GitLab/ArgoCD ChatOps.

```mermaid
flowchart LR
    Dev["Developer Push / MR"] --> GL["GitLab CE (HA)<br/>Git + Issues + CI/CD"]
    GL -->|"Pre-merge Checks<br/>(K8s Runner + OpenBao OIDC)"| GL
    GL -->|"Warehouse Watch<br/>(main branch)"| Kargo["Kargo<br/>(helm-template + git-open-pr)"]
    Kargo -->|"Rendered Manifests<br/>(manifests branch)"| GL
    Kargo -->|"argocd-update"| Argo["Argo CD"]
    Argo -->|"Reconcile"| Cluster["cl01tl Workloads"]
    GL -->|"Push Mirrors (CE)"| DR["ps10rp Gitea + GitHub"]
    GL -->|"Native GitLab Integration"| Hookshot["matrix-hookshot"]
    Argo -->|"Webhooks / Notifications"| Hookshot
    Hookshot --> Tuwunel["Tuwunel (Matrix)<br/>+ Discord/WhatsApp Bridges"]
```

> [!TIP]
> **Migrate to Kargo first, then GitLab.** Because Kargo is forge-agnostic (supporting both Gitea and GitLab via `git-clone`, `git-push`, and `git-open-pr`), adopting Kargo while still on Gitea isolates risk and eliminates the need to port `render-manifests.yaml` and `argocd-sync.yaml` to GitLab CI. Tuwunel can be swapped independently at any time.

---

## Part 1: Kargo & Argo CD Integration

### What Kargo Replaces

Moving post-merge rendering and promotion to Kargo removes the heaviest custom GitOps glue from [Workflows & Automation](../Configuration/workflows.md):

| Current Component                                                                  | With Kargo + GitLab                                                                                                                                                        |
| :--------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `infrastructure/.gitea/workflows/render-manifests.yaml`                            | **Eliminated.** Replaced by Kargo `Warehouse` + `Stage` promotion steps (`git-clone` → `helm-update-chart` → `helm-template` → `git-commit` → `git-push` / `git-open-pr`). |
| `infrastructure-manifests/.gitea/workflows/argocd-sync.yaml`                       | **Eliminated.** Kargo's native `argocd-update` step triggers refresh/sync and waits for `Synced` + `Healthy`.                                                              |
| `pr-gitea.py` (manifest sync PRs)                                                  | **Eliminated for manifest sync.** Kargo's built-in `git-open-pr` / `git-wait-for-pr` steps natively support both Gitea PRs and GitLab MRs.                                 |
| `test-chart.yaml` (lint, `kubeconform`, server-side dry-run, Trivy, `argocd-diff`) | **Stays in CI (GitLab CI).** Kargo intentionally avoids arbitrary shell scripts; pre-merge validation remains in CI.                                                       |

### Design Considerations for ~130 Helm Charts

1. **Per-App Stages Generated via `stack` Chart**: Kargo's `helm-template` step renders one chart per step. Rather than a single monolithic Stage, generate a `Warehouse` + `Stage` per app (or logical tier) from the `stack` chart using `includePaths: ["clusters/cl01tl/helm/<app>/**"]` so changing one chart only renders and promotes that app.
2. **Cluster `apiVersions`**: Currently `render-manifests.yaml` queries live cluster API versions (`mise run kube:api-versions`). Kargo's `helm-template` step takes an explicit `apiVersions` / `kubeVersion` list in the Stage spec. Maintain this list centrally in shared values and validate zero-diff output against `helm-render.sh` on 1–2 pilot apps (`blog`, `docs`) before rolling out cluster-wide.
3. **Lightweight Footprint**: Kargo runs as lightweight Go controllers (~200–400 MiB RAM) and supports [Pocket ID](../../Applications/cl01tl/pocket-id-operator.md) OIDC natively.

### CI & Promotion Alternatives Evaluated

| Tool                               | Role                                         | Verdict for `cl01tl`                                                                                                                                                                                                       |
| :--------------------------------- | :------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Argo CD Source Hydrator**        | Built-in Argo CD rendered-manifests pattern  | Simpler than Kargo if multi-stage promotion, Freight tracking, and MR gates aren't needed; less mature than Kargo.                                                                                                         |
| **Argo Workflows (+ Argo Events)** | K8s-native DAG/batch engine                  | **Skip for PR CI if moving to GitLab.** Requires Argo Events + manual Git status callbacks and lacks native MR UI. Only useful if replacing `act_runner` on Gitea/Forgejo or for standalone `CronWorkflow` ops/batch jobs. |
| **Forgejo (+ Woodpecker CI)**      | Lightweight Git forge + K8s CI               | Best fallback if avoiding GitLab's RAM footprint is prioritized over GitLab's unified CI/issue ecosystem.                                                                                                                  |
| **OneDev**                         | Lightweight all-in-one Git + K8s CI + Kanban | ~1–2 GiB RAM and MIT-licensed, but smaller ecosystem (no native Pipedash or Kaneo providers).                                                                                                                              |

---

## Part 2: Gitea to GitLab CE Migration

### Coupling Inventory

| Area                          | Current Gitea Setup                                                                                                                                                                                                                     | GitLab CE Target                                                                                                              |
| :---------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------- |
| **GitOps / Argo CD**          | `stack` templates point to `http://gitea-http.gitea:3000/...`; `argocd` has `accounts.gitea`                                                                                                                                            | Point `repoURL` to internal GitLab service; reissue CI diff token                                                             |
| **CI/CD Workflows**           | ~40 `.gitea/workflows/*.yaml` across `infrastructure`, `infrastructure-manifests`, `helm-charts`, `docs`, `blog`                                                                                                                        | Port remaining non-Kargo workflows to `.gitlab-ci.yml` + `gitlab-runner` K8s executor; reuse `.gitea/scripts/*`               |
| **PR Automation**             | `pr-gitea.py` (Gitea REST API)                                                                                                                                                                                                          | Minimal GitLab MR comment helper (`mr-gitlab.py` or `glab`) for `test-chart` diffs only                                       |
| **OpenTofu State**            | `tofu/buckets` and `tofu/harbor` use Gitea Terraform HTTP backend                                                                                                                                                                       | GitLab native Terraform/OpenTofu HTTP backend (`/api/v4/projects/<id>/terraform/state/<name>`) via `tofu init -migrate-state` |
| **CI Secrets**                | Projected K8s ServiceAccount tokens (`audience: openbao`)                                                                                                                                                                               | GitLab native OIDC `id_tokens:` → [OpenBao](../../Applications/cl01tl/openbao.md) JWT auth                                    |
| **Renovate**                  | Per-repo `.gitea/workflows/renovate.yaml`                                                                                                                                                                                               | Scheduled GitLab CI pipeline (`platform=gitlab`)                                                                              |
| **Container / Helm Registry** | Already hosted in [Harbor](../../Applications/cl01tl/harbor.md)                                                                                                                                                                         | Keep Harbor; disable GitLab's bundled Container Registry                                                                      |
| **App Integrations**          | [Pipedash](../../Applications/cl01tl/pipedash.md), [Kaneo](../../Applications/cl01tl/kaneo.md), [LibreChat](../../Applications/cl01tl/librechat.md) (`gitea-mcp`), [Homepage](../../Applications/cl01tl/homepage.md), Blackbox, Postfix | Pipedash & Kaneo both support self-hosted GitLab natively; swap LibreChat to a GitLab MCP server                              |
| **Chart Metadata & Docs**     | ~130 `Chart.yaml` `sources:` URLs + `gitea.md`                                                                                                                                                                                          | Bulk-update `sources:` URLs; add `gitlab.md` and update skills/docs                                                           |

> [!NOTE]
> **Pipedash & Kaneo Compatibility:**
>
> - **Pipedash** (`hcavarsan/pipedash`) has first-class GitLab CI support—swap `GITEA_TOKEN` for `GITLAB_TOKEN` in `pipedash/values.yaml`.
> - **Kaneo** (`usekaneo/kaneo`) natively supports self-hosted GitLab (two-way issue sync, MR/branch status automation, label filtering) via project Integrations + webhook (`/api/gitlab-integration/project/{projectId}`).

### GitLab CE Licensing & Collaboration

- **Included Free in CE:** Unlimited repos, GitLab CI/CD + K8s runners, **push mirroring** (covers `ps10rp` and GitHub DR mirrors), OpenTofu HTTP state backend, OIDC SSO, webhooks, issues, milestones, time tracking, and **1 Kanban board per project**.
- **Locked Behind Premium/Ultimate:** Pull mirroring, multiple issue boards per project, Epics/roadmaps, scoped labels (`env::prod`), issue weights, server-side push rules, MR approval rules / Merge Trains, built-in Security Dashboards (Trivy still runs in CI and posts MR comments), and GitLab Duo AI.
- **Chat:** GitLab has no built-in chat app (bundled Mattermost is deprecated). Route GitLab events into Matrix via `matrix-hookshot`.

### Phased Migration Execution

1. **Phase 1 — Kargo on Gitea:** Deploy Kargo, pilot on 1–2 apps (`blog`, `docs`), validate zero-diff Helm rendering, and roll out across `cl01tl` to retire `render-manifests.yaml` and `argocd-sync.yaml`.
2. **Phase 2 — Deploy GitLab Side-by-Side:** Deploy the official `gitlab/gitlab` Helm chart (`gitlab.alexlebens.dev`) reusing external CNPG, Valkey, Garage S3, Pocket ID OIDC, and Traefik; disable all bundled subcharts (Postgres, Redis, MinIO, Registry, NGINX, Prometheus, Cert-Manager).
3. **Phase 3 — Import Repos & Migrate OpenTofu State:** Use GitLab's built-in Gitea importer (preserves history, issues, labels, and PRs as MRs); configure push mirrors to [`ps10rp` Gitea](../../Applications/ps10rp/gitea.md) and GitHub; run `tofu init -migrate-state` for `tofu/buckets` and `tofu/harbor`.
4. **Phase 4 — Port Remaining CI Pipelines:** Start with `blog`/`docs`, then `helm-charts`, then `infrastructure` (`test-chart`, `prettier`, `renovate`, `tofu-*`, `rebalance-backup-schedules`).
5. **Phase 5 — Cut Over Kargo, Argo CD & Integrations:** Freeze Gitea merges, run final sync, update Kargo + Argo CD `repoURL`s and credentials, switch Pipedash/Kaneo/LibreChat/Homepage/Blackbox.
6. **Phase 6 — Decommission Gitea:** Keep Gitea scaled-down/read-only for 1–2 weeks, batch-update `Chart.yaml` `sources:`, then remove the `gitea` chart and clean up OpenBao/Garage S3/Cloudflare resources.

---

## Part 3: 5-NUC High Availability & Backup Architecture

### N+1 HA Topology (Survives Any Single-Node Outage)

Assuming the planned **5-NUC cluster** (**2× 64 GB workers + 3× 32 GB control/workload nodes = 224 GB RAM**), full single-node-outage HA for GitLab fits comfortably in **~12–16 GiB RAM** (~6–7% of total cluster memory):

| Component                               |            Replicas            | Placement & Storage                                                       | Single-Node Outage Behavior                             |   Est. RAM   |
| :-------------------------------------- | :----------------------------: | :------------------------------------------------------------------------ | :------------------------------------------------------ | :----------: |
| **Webservice** (Puma + Workhorse)       |             **2**              | Strict `podAntiAffinity`; prefer **2× 64 GB** workers                     | Zero downtime; Traefik routes to surviving pod          |  ~3.5–5 GiB  |
| **Sidekiq**                             |             **2**              | Strict `podAntiAffinity` across nodes                                     | Zero downtime; background jobs continue                 |   ~2–3 GiB   |
| **GitLab Shell** (SSH)                  |             **2**              | Strict `podAntiAffinity` across nodes                                     | Zero downtime for Git over SSH                          |   ~200 MiB   |
| **GitLab Runner**                       |             **2**              | Strict `podAntiAffinity` across nodes                                     | Zero downtime; job pods run on surviving 4 nodes        |   ~200 MiB   |
| **Gitaly + Praefect** _(Active Git HA)_ | **3× Gitaly**, **2× Praefect** | Spread across 3 nodes; `local-path` NVMe (avoids Ceph double-replication) | **Zero downtime** for Git reads & writes (2/3 quorum)   | ~2.5–3.5 GiB |
| **PostgreSQL (CNPG)**                   |             **3**              | 1 primary + 2 standbys across 3 nodes (GitLab + Praefect DBs)             | Automatic failover in seconds                           |  ~1.5–2 GiB  |
| **Valkey (Sentinel HA)**                |             **3**              | 3-node Sentinel across 3 nodes                                            | Automatic failover; preserves sessions & Sidekiq queues |   ~500 MiB   |
| **Anubis** _(if public)_                |             **2**              | Strict `podAntiAffinity` + **shared Valkey backend**                      | Zero downtime without PoW state desync                  |   ~100 MiB   |
| **Garage S3 / Traefik / Cloudflared**   |          Existing HA           | Existing multi-node deployment                                            | Survives 1-node loss natively                           |   Existing   |

> [!IMPORTANT]
> **Gitaly HA Tradeoff:** Running **1× Gitaly on `ceph-block`** instead of **3× Gitaly + 2× Praefect** saves ~2 GiB RAM and reduces complexity, at the cost of a ~30–60s Git blip only when the specific node hosting Gitaly fails or reboots. Add `PodDisruptionBudget`s (`minAvailable: 1` for 2-replica services; `minAvailable: 2` for 3-node quorums) for clean rolling upgrades.

### Backup & Disaster Recovery Structure

Unlike Gitea's manual `00:00 UTC` coordination across VolSync, Barman, and S3, GitLab uses an **application-aware backup tool (`backup-utility`)** run via the Helm chart's **Toolbox CronJob**:

1. **Encryption Secrets (`gitlab-rails-secret`) — Critical:** Excluded from GitLab backup archives by design. Store in **OpenBao** (backed up via Raft snapshots) so restored databases can decrypt CI variables, tokens, webhooks, and 2FA seeds.
2. **PostgreSQL + Gitaly (`backup-utility`):** Runs `pg_dump` and streams consistent Git bundles via **`gitaly-backup`** (fully compatible with 3× Gitaly + Praefect) into a timestamped tarball uploaded to a Garage S3 backup bucket (`gitlab-backups`).
3. **Object Storage (Garage S3):** Include directly in `backup-utility` while total size is small, or pass `--skip lfs,artifacts,uploads,packages` and rely on existing Garage S3 bucket backups as storage grows.
4. **No VolSync on Gitaly PVCs:** Do not snapshot Gitaly PVCs with VolSync when using Praefect (risks desyncing Praefect's replication DB). Keep CNPG Barman WAL archiving as a secondary DB-only PITR layer.
5. **Restore Constraint:** `backup-utility --restore -t <timestamp>` restores Postgres, Gitaly/Praefect, and S3 in one pass, but **must target the exact same GitLab version** that created the backup (tracked via pinned chart versions in GitOps).

### Remaining `ceph-filesystem` Consumers After Removing Gitea

Removing Gitea leaves only **3 apps** on `cl01tl` using `ceph-filesystem` (all genuinely requiring `ReadWriteMany` across multiple pods):

| App                                                     | PVC                            |  Size   | Shared Usage                                                               |
| :------------------------------------------------------ | :----------------------------- | :-----: | :------------------------------------------------------------------------- |
| [Foldergram](../../Applications/cl01tl/foldergram.md)   | `foldergram-gallery-favorites` | `50Gi`  | Shared RWX between `main` and `sync` pods (`/gallery/Favorites`)           |
| [qBittorrent](../../Applications/cl01tl/qbittorrent.md) | `qbittorrent-config-data`      |  `1Gi`  | Shared RWX between `qbittorrent` and companion controllers (`qbit-manage`) |
| [Tdarr](../../Applications/cl01tl/tdarr.md)             | `tdarr-cache`                  | `100Gi` | Shared transcode cache (`/tcache`) between `server` and `node` pods        |

_(Retiring CephFS entirely is optional and only possible by moving Tdarr/Foldergram RWX shares to Synology NFS and co-locating qBittorrent's companion containers.)_

---

## Part 4: Replacing Matrix Synapse with Tuwunel

### Architecture Comparison

| Aspect                    | Current ([Matrix Synapse](../../Applications/cl01tl/matrix-synapse.md)) | Target (Tuwunel)                                                                                                     |
| :------------------------ | :---------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------- |
| **Runtime & Footprint**   | Python Synapse (`~679Mi` requested) + CNPG Postgres + Valkey            | Rust binary + **embedded RocksDB** on a single PVC (backed up via VolSync); eliminates Synapse's Postgres & Valkey   |
| **Authentication**        | Native Pocket ID OIDC                                                   | Native Pocket ID OIDC (no separate Matrix Authentication Service / MAS required)                                     |
| **Appservices & Bridges** | Mounted registration YAMLs in `/synapse/config/conf.d/`                 | Registered dynamically via admin room (`!admin appservices register`); supports modern bridge MSCs (`MSC3202`, E2EE) |

### Bridges & Homelab ChatOps Integration

- **Existing Bridges Stay Intact:** `mautrix-discord`, `mautrix-whatsapp`, and `matrix-hookshot` remain deployed in `cl01tl`—only their `homeserver.address` and appservice registration target Tuwunel.
- **GitLab ↔ Matrix (via `matrix-hookshot`):** Hookshot includes native GitLab integration (MR/issue/pipeline updates plus bidirectional bot commands from [Element Web](../../Applications/cl01tl/element-web.md)).
- **Argo CD & Kargo ↔ Matrix:** Route Argo CD Notifications and Kargo webhooks into `matrix-hookshot` (or [n8n](../../Applications/cl01tl/n8n.md)).

> [!WARNING]
> **Clean-Slate Migration Required:** There is no automated database converter from Synapse (PostgreSQL) to Tuwunel (RocksDB). Cutting `matrix.alexlebens.dev` over to Tuwunel requires recreating user accounts via Pocket ID OIDC, re-registering appservices and re-linking Discord/WhatsApp bridge sessions (external chat history repopulates from Discord/WhatsApp), and updating room IDs for homelab alert rooms.
