---
title: Workflows & Automation
description: Overview of CI/CD automation pipelines, GitLab CI jobs, validation gates, and GitOps synchronization
icon: material/source-branch
---

<h1 align="center">Workflows & Automation</h1>

<div align="center">
  <a href="https://gitlab.alexlebens.dev/homelab/infrastructure/-/pipelines" class="md-button md-button--app">GitLab Pipelines</a>
</div>

</br>

> [!NOTE]
> CI/CD moved from Gitea Actions to **GitLab CI** (`.gitlab-ci.yml`). The legacy `gitea` instance has been decommissioned.

### Overview

Infrastructure validation, security scans, OpenTofu provisioning, and operational schedules are automated via **GitLab CI** hosted on the in-cluster [`gitlab`](../../Applications/cl01tl/gitlab.md) instance (`https://gitlab.alexlebens.dev`, group `homelab`). The `infrastructure`, `helm-charts`, `docs`, and `blog` projects each define a `.gitlab-ci.yml`.

Jobs execute on the `gitlab-runner` Kubernetes executor pool, with toolchains installed via `mise install` (cached with the GitLab CI cache). Image builds use the shared in-cluster BuildKit daemon, and secrets are fetched dynamically from OpenBao at runtime (see below). Pipelines run for merge requests, the default branch, schedules, and manual `web` pipelines; the `infrastructure` pipeline ends with a Renovate job and uses ntfy notifications from the shared `homelab/ci-templates` project.

---

### Pipeline Architecture

Stages in `infrastructure/.gitlab-ci.yml`: `detect` → `test` → `plan` → `apply` → `deploy` → `release` → `maintenance` → `renovate`.

```mermaid
flowchart TD
    subgraph Triggers["Events & Schedules"]
        MR["Merge Request"]
        Push["Push to main"]
        Sched["Pipeline Schedules"]
        Web["Manual web pipeline"]
    end

    subgraph CI["Validation & Gates (detect / test / plan)"]
        TestChart["test-chart\n(Lint, Render, Kubeconform, Trivy, Harbor Warm, ArgoCD Diff)"]
        TestDocker["test-docker\n(Compose Config, dclint, Trivy)"]
        TestTofu["test-tofu\n(tofu fmt, validate, Trivy)"]
        TestMise["test-mise\n(ShellCheck, BATS, Ruff, pytest)"]
        TestOther["test-renovate, test-talos, lint-ci, prettier"]
        TofuPlan["tofu-buckets-plan / tofu-harbor-plan / tofu-unifi-plan / tofu-gitlab-plan"]
    end

    subgraph GitOps["Deployment & Automation (apply / deploy / release / maintenance)"]
        TofuApply["tofu-buckets-apply / tofu-harbor-apply / tofu-unifi-apply / tofu-gitlab-apply"]
        KargoSync["sync-kargo-projects\n(Push generated Kargo manifests to manifests branch)"]
        Periphery["update-komodo-periphery"]
        Release["release-model-image"]
        Maint["sync-kargo-api-versions, rebalance-backup-schedules, prune-branches"]
        Renovate["renovate"]
    end

    MR --> TestChart
    MR --> TestDocker
    MR --> TestTofu
    MR --> TestMise
    MR --> TestOther
    MR --> TofuPlan

    Push --> TofuApply
    Push --> KargoSync
    Push --> Periphery
    Push --> Release
    Push --> Renovate

    Sched --> Maint
    Sched --> Renovate
    Sched --> Release
    Web --> TofuApply
    Web --> KargoSync
    Web --> Periphery
    Web --> Maint
```

---

### Job Catalog

The following table summarizes the jobs configured in `.gitlab-ci.yml` in the `infrastructure` repository (`homelab/infrastructure`):

| Job                                                                                | Stage         | Triggers                                                                                                                             | Scope / Purpose                                                                                                                                                                                                                                     |
| :--------------------------------------------------------------------------------- | :------------ | :----------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detect-helm`, `detect-docker`, `detect-periphery`                                 | `detect`      | MR (Helm / `hosts/**`), `main` push (Komodo Periphery paths), or `web` variables                                                     | Runs `ci:detect-helm`, `ci:detect-docker`, and `ci:detect-periphery` to scope downstream jobs to the changed charts and hosts via dotenv artifacts; `detect-helm` also generates `child-test-charts.yml` for the dynamic chart validation pipeline. |
| `test-chart`                                                                       | `test`        | MR touching `clusters/*/helm/**` and related CI scripts                                                                              | Trigger job that runs the generated `child-test-charts.yml` dynamic child pipeline (`strategy: depend`), fanning out per-cluster schema preparation and parallel per-chart validation and script-test jobs (see below).                             |
| `test-docker`                                                                      | `test`        | MR touching `hosts/**`; `web` with `RUN_DOCKER_TEST=true`                                                                            | Validates host-level Docker Compose stacks (Compose config, dclint, Trivy).                                                                                                                                                                         |
| `test-tofu`                                                                        | `test`        | MR touching `tofu/**`                                                                                                                | Runs `mise run check:tofu` (formatting, validation, security scanning).                                                                                                                                                                             |
| `test-mise`, `test-renovate`, `test-talos`                                         | `test`        | MR touching the relevant paths                                                                                                       | Validates `.mise` Bash/Python tasks, `renovate.json`, and Talos configuration.                                                                                                                                                                      |
| `prettier`                                                                         | `test`        | MR and `web` pipelines                                                                                                               | Enforces formatting via `mise run check:prettier`.                                                                                                                                                                                                  |
| `lint-ci`                                                                          | `test`        | MR / `main` push when `.gitlab-ci.yml` or `.gitlab/ci/**` changes                                                                    | Lints the CI configuration via `mise run check:workflows` (GitLab CI Lint API).                                                                                                                                                                     |
| `secret_detection`, `semgrep-sast`                                                 | `test`        | MR pipelines                                                                                                                         | GitLab CE Secret Detection and SAST source-code scanners via `.gitlab/ci/security.yml` (`allow_failure: true`); Trivy remains active for Helm/Kubernetes scanning.                                                                                  |
| `tofu-buckets-plan`, `tofu-harbor-plan`, `tofu-unifi-plan`, `tofu-gitlab-plan`     | `plan`        | MR touching the respective `tofu/*` stack (buckets also on S3-enabled chart changes)                                                 | Runs `tofu plan` (`mise run tofu:plan`) after fetching secrets from OpenBao.                                                                                                                                                                        |
| `tofu-buckets-apply`, `tofu-harbor-apply`, `tofu-unifi-apply`, `tofu-gitlab-apply` | `apply`       | `main` push on matching paths; `web` with `RUN_TOFU_APPLY` set to the stack name; `tofu-gitlab-apply` also on schedule `tofu-weekly` | Applies the stack with `tofu apply -auto-approve`, serialized per stack with `resource_group`. Skipped when a newer commit exists on `main`. `tofu-weekly` rotates bot PATs written to OpenBao and `RENOVATE_TOKEN`.                                |
| `sync-kargo-projects`                                                              | `deploy`      | `main` push touching `clusters/*/helm/**`; `web` with `RUN_SYNC_KARGO_PROJECTS=true`                                                 | Generates Kargo `Project`, `Stage`, and `Warehouse` manifests (`ci:sync-kargo-projects`) and pushes them to the `manifests` branch.                                                                                                                 |
| `update-komodo-periphery`                                                          | `deploy`      | Follows `detect-periphery`                                                                                                           | Updates Komodo Periphery agents on affected hosts over SSH (see [Update Komodo Hosts](../../Guides/Komodo/update-hosts.md)).                                                                                                                        |
| `release-model-image`                                                              | `release`     | `main` push on `images/**`; `web` with `RUN_RELEASE_MODELS=true`                                                                     | Packages and pushes GGUF model OCI images to Harbor (runner image builds moved to `homelab/ci-images`).                                                                                                                                             |
| `sync-kargo-api-versions`                                                          | `maintenance` | Schedule `sync-kargo-api-versions`; `web` with `RUN_SYNC_KARGO_API_VERSIONS=true`                                                    | Queries live cluster API versions and opens a merge request (`auto/sync-kargo-api-versions`, labeled `Automated`) updating `api-versions.yaml`.                                                                                                     |
| `rebalance-backup-schedules`                                                       | `maintenance` | Schedule `rebalance-backup-schedules`; `web` with `RUN_REBALANCE_BACKUPS=true`                                                       | Staggers backup schedules and opens a merge request (`auto/rebalance-backup-schedules`, labeled `Automated`).                                                                                                                                       |
| `prune-branches`                                                                   | `maintenance` | Schedule `prune-branches`; `web` with `RUN_PRUNE_BRANCHES=true`                                                                      | Runs `mise run ci:prune-branches` to clean up stale automation branches.                                                                                                                                                                            |
| `tofu-drift`                                                                       | `maintenance` | Schedule `tofu-weekly`; `web` with `RUN_TOFU_DRIFT=true`                                                                             | Runs `tofu plan -detailed-exitcode` across `buckets`, `harbor`, `unifi`, and `gitlab`; `notify-tofu-weekly` sends `ntfy` alerts on drift or `tofu/gitlab` rotation.                                                                                 |
| `renovate`                                                                         | `renovate`    | Schedule `renovate`; `main` push                                                                                                     | Self-hosted Renovate against `gitlab.alexlebens.dev` for container images, Helm charts, and dependencies.                                                                                                                                           |

---

### Chart Validation Pipeline (`test-chart`)

Every merge request that modifies a Helm chart under `clusters/*/helm/` triggers a dynamic child pipeline (`child-test-charts.yml`) generated by `detect-helm`:

1. **Change Detection & Child Pipeline Generation (`mise run ci:detect-helm`)**:
    - Determines the exact subset of charts and chart script suites modified in the merge request relative to the base branch across all clusters (`--all-clusters`).
    - Emits `helm.env` (dotenv) and generates `child-test-charts.yml`, which `test-chart` executes via `trigger:include:artifact` (`strategy: depend`).
    - If no valid charts or scripts changed, generates a single `no-chart-changes` no-op job so the child pipeline always succeeds.
2. **Per-Cluster Schema Preparation (`prepare-schemas:<cluster>`)**:
    - Runs once per affected cluster (`mise run ci:test-chart --schemas-only --cluster <cluster>`).
    - Installs Python dependencies (`uv sync --frozen`) and extracts CRD JSON schemas into `.cache/schemas/<cluster>`, passing them as artifacts to that cluster's chart jobs.
3. **Parallel Per-Chart Validation (`test-chart:<cluster>/<chart>`) & Scripts (`test-chart-scripts:<cluster>/<chart>`)**:
    - Runs one job per changed chart via `mise run ci:test-chart --charts "<cluster>/<chart>"` (queued against available `gitlab-runner` slots), forwarding `MR_IID` from the parent MR pipeline for comment upserts.
    - Runs one job per changed chart containing `scripts/` or `tests/` (`shellcheck`, `ruff check`, and `bats`).
4. **Chart Linting (`mise run check-chart --step lint`)**:
    - Executes `helm lint` against the chart and its dependencies.
5. **Template Rendering (`mise run check-chart --step render`)**:
    - Generates raw Kubernetes manifests from the chart values, resolving cluster API versions and custom CRD definitions.
6. **Harbor Cache Validation & Warming (`mise run ci:harbor-warm`)**:
    - Parses all container image references in the rendered templates.
    - Ensures images use pinned digests (`tag@sha256:...`) pointing to `harbor.alexlebens.dev`.
    - Uses `crane` to pre-warm the internal Harbor pull-through cache and comments on the merge request with image warming status.
7. **Security Scanning (`mise run check-chart --step trivy`)**:
    - Evaluates rendered manifests against Aqua Security misconfiguration rules (Trivy).
    - Enforces cluster security baselines, checking for privilege escalation, seccomp profiles, and capability drops.
    - Consults both global `.trivyignore` and chart-level `.trivyignore` rules for approved exemptions.
8. **Schema Validation (`mise run check-chart --step kubeconform`)**:
    - Validates all manifests against the target Kubernetes version schema (`KUBECONFORM_VERSION: 0.8.0`) and custom CRD schemas.
    - Caches cluster CRD schemas dynamically based on a SHA256 fingerprint of the cluster's `/openapi/v3` discovery schema index, automatically busting cache when CRD specs or cluster API versions change.
9. **ArgoCD Diff Inspection (`mise run ci:argocd-diff`)**:
    - Compares the rendered template against the live ArgoCD application state and posts a formatted diff directly to the merge request comment thread.

---

### Secret Management & Runner Authentication

To keep pipelines secure and avoid storing static API tokens or cloud credentials in project variables:

- **OpenBao Authentication**: Jobs needing sensitive credentials (such as OpenTofu S3, Harbor, and UniFi provisioning) call `mise run tofu:fetch-secrets` (`.mise/tasks/tofu/fetch-secrets`).
- **GitLab ID Tokens (JWT)**: Tofu jobs request a GitLab `id_tokens` JWT (`OPENBAO_ID_TOKEN`, audience `https://bao.alexlebens.dev`) and log in via OpenBao JWT auth with the `gitlab-infrastructure` role. When no ID token is present, the script falls back to Kubernetes auth with the runner's projected ServiceAccount token and the `gitlab-runner` role.
- **In-Tofu Secret Reads**: The script exports a masked `TF_VAR_openbao_token`. Each OpenTofu stack then reads its own secrets directly from OpenBao through the `vault` provider.
- **State Backend**: OpenTofu state is stored in GitLab's Terraform state backend (`homelab/infrastructure`), authenticated in CI with `gitlab-ci-token` and `CI_JOB_TOKEN`.

---

### GitOps Synchronization Flow

```mermaid
sequenceDiagram
    autonumber
    actor Developer
    participant GitLab as GitLab MR
    participant CI as GitLab CI
    participant InfraRepo as infrastructure (main)
    participant ManifestBranch as infrastructure (manifests)
    participant Kargo as Kargo
    participant Argo as ArgoCD

    Developer->>GitLab: Opens MR with Helm Chart changes
    GitLab->>CI: Runs detect-helm and test-chart
    CI-->>GitLab: Posts Harbor Cache & ArgoCD Diff comments
    Developer->>GitLab: Merges MR into main
    GitLab->>InfraRepo: Commits changes to main
    GitLab->>CI: Runs sync-kargo-projects
    CI->>ManifestBranch: Pushes generated Kargo project manifests
    Kargo->>InfraRepo: Detects new Freight for changed charts
    Kargo->>ManifestBranch: Renders chart and pushes manifests
    Argo->>ManifestBranch: Detects new commit on manifests branch
    Argo->>Argo: Reconciles live cluster state
```
