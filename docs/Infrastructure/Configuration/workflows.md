---
title: Workflows & Automation
description: Overview of CI/CD automation pipelines, Gitea Actions workflows, validation gates, and GitOps synchronization
icon: material/source-branch
---

<h1 align="center">Workflows & Automation</h1>

<figure markdown="span">
  ![Gitea Actions](/images/logos/gitea.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Continuous Integration, Automated Validation, and GitOps Pipelines powered by Gitea Actions.</figcaption>
</figure>

</br>

### Overview

All infrastructure validation, deployment rendering, security scans, and operational schedules are automated via **Gitea Actions** hosted on the in-cluster [`gitea`](../../Applications/cl01tl/gitea.md) instance.

Workflows execute on a self-hosted `act_runner` pool deployed as a Kubernetes StatefulSet with dedicated Docker-in-Docker (DinD) engines. Toolchains are installed dynamically via `mise install` into the persistent `/cache/mise` runner cache volume (with tool/provider and action caches persisted under `/cache/uv`, `/cache/bun`, `/cache/tofu`, and `/root/.cache/act`), and secrets/tokens are fetched dynamically from OpenBao at runtime using in-cluster projected ServiceAccount tokens.

---

### Pipeline Architecture

```mermaid
flowchart TD
    subgraph Triggers["Events & Schedules"]
        PR["Pull Request to main"]
        Merge["Merge to main"]
        Cron["Scheduled Crons"]
        Manual["workflow_dispatch"]
    end

    subgraph CI["Validation & Gates"]
        TestHelm["test-chart.yaml\n(Lint, Scripts, Kubeconform, Harbor Warm, Trivy, Dry-Run)"]
        TestDocker["test-docker.yaml\n(Compose Config, dclint, Trivy)"]
        TestTofu["test-tofu.yaml\n(tofu fmt, validate, Trivy)"]
        TestRenovate["test-renovate.yaml\n(renovate-config-validator)"]
        TestMise["test-mise.yaml\n(ShellCheck, BATS, Ruff, pytest)"]
        TofuBucketsPlan["tofu-buckets-plan.yaml\n(OpenTofu Bucket Plan + PR Comment)"]
        TofuHarborPlan["tofu-harbor-plan.yaml\n(OpenTofu Harbor Plan + PR Comment)"]
        Prettier["prettier.yaml\n(Code formatting)"]
    end

    subgraph GitOps["Deployment & Automation"]
        Render["render-manifests.yaml\n(Render Helm -> Push to infrastructure-manifests)"]
        TofuBucketsApply["tofu-buckets-apply.yaml\n(OpenTofu S3 Bucket Provisioning)"]
        TofuHarborApply["tofu-harbor-apply.yaml\n(OpenTofu Harbor Projects)"]
        Rebalance["rebalance-backup-schedules.yaml\n(Automated schedule staggering)"]
        PruneBranches["prune-branches.yaml\n(Prune stale auto/* and tmp/* branches)"]
        Renovate["renovate.yaml\n(Automated dependency updates)"]
    end

    PR --> TestHelm
    PR --> TestDocker
    PR --> TestTofu
    PR --> TestRenovate
    PR --> TestMise
    PR --> TofuBucketsPlan
    PR --> TofuHarborPlan
    PR --> Prettier

    Merge --> Render
    Merge --> TofuBucketsApply
    Merge --> TofuHarborApply

    Cron --> Rebalance
    Cron --> PruneBranches
    Cron --> Render
    Cron --> Renovate
    Manual --> TofuBucketsApply
    Manual --> TofuHarborApply
    Manual --> PruneBranches
    Manual --> Render
    Manual --> TestDocker
```

---

### Workflow Catalog

The following table summarizes all active workflows configured under `.gitea/workflows/` in the `infrastructure` repository:

| Workflow                       | File                              | Triggers                                                                       | Scope / Purpose                                                                                                                                                                                                                                                            | Key Tools                                        |
| :----------------------------- | :-------------------------------- | :----------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------- |
| **Test Chart**                 | `test-chart.yaml`                 | `pull_request` (`clusters/cl01tl/helm/**`)                                     | Comprehensive PR validation pipeline for Helm charts. Detects changed charts, executes linting, validates schemas, verifies/warms Harbor cache, runs security scans, and performs server-side dry-run application.                                                         | Helm, Kubectl, Kubeconform, Crane, Trivy, ArgoCD |
| **Render Manifests**           | `render-manifests.yaml`           | `pull_request` (closed/merged), `workflow_dispatch`                            | Bootstrap, pruning, and break-glass rendering pipeline. On merged PRs, bootstraps newly added charts absent from `manifests` and prunes directories for deleted charts while skipping existing Kargo-managed charts; `workflow_dispatch` runs a full render of all charts. | Helm, yq, Git                                    |
| **Test OpenTofu**              | `test-tofu.yaml`                  | `pull_request` (`tofu/**`, `test-tofu.yaml`, `.pre-commit-config.yaml`)        | Continuous static analysis and validation for OpenTofu IaC. Verifies HCL code formatting (`tofu fmt`), checks syntax and provider definitions (`tofu validate`), and scans for security misconfigurations.                                                                 | OpenTofu, Trivy                                  |
| **OpenTofu Buckets Plan**      | `tofu-buckets-plan.yaml`          | `pull_request` (`tofu/buckets/**`, `values.yaml` S3 sections)                  | Runs `tofu plan` for declarative S3 bucket changes and publishes plan outputs as interactive review comments directly on the PR.                                                                                                                                           | OpenTofu, OpenBao, jq                            |
| **OpenTofu Harbor Plan**       | `tofu-harbor-plan.yaml`           | `pull_request` (`tofu/harbor/**`)                                              | Runs `tofu plan` for Harbor projects and retention policies and publishes the plan as a PR comment.                                                                                                                                                                        | OpenTofu, OpenBao, jq                            |
| **OpenTofu Buckets Apply**     | `tofu-buckets-apply.yaml`         | `push` (`main`), `workflow_dispatch`                                           | Provisions and synchronizes Garage S3 buckets, CORS rules, and bucket policies against target storage tiers across DSM, Talos, and Backblaze B2.                                                                                                                           | OpenTofu, OpenBao                                |
| **OpenTofu Harbor Apply**      | `tofu-harbor-apply.yaml`          | `push` (`main`, `tofu/harbor/**`), `workflow_dispatch`                         | Applies Harbor project and retention policy configuration using the dedicated Harbor robot credentials from OpenBao (`cl01tl/harbor/tofu`).                                                                                                                                | OpenTofu, OpenBao                                |
| **Test Docker**                | `test-docker.yaml`                | `pull_request` (`hosts/**`), `workflow_dispatch`                               | Validates host-level Docker Compose stacks across standalone hosts (e.g. Raspberry Pi nodes). Lints Compose specifications and scans container images.                                                                                                                     | Docker Compose, dclint, Trivy                    |
| **Rebalance Backup Schedules** | `rebalance-backup-schedules.yaml` | `schedule` (`0 4 1 * *`), `workflow_dispatch`                                  | Monthly automation that recalculates, balances, and staggers all Postgres, VolSync, and S3 backup cron jobs into collision-free off-peak windows, automatically submitting a PR if changes occur.                                                                          | Python 3, ntfy                                   |
| **Sync Kargo API Versions**    | `sync-kargo-api-versions.yaml`    | `schedule` (`0 15 * * *`), `pull_request` (closed/merged), `workflow_dispatch` | Scheduled and CRD-event-driven automation that queries live `cl01tl` Kubernetes version and API versions and opens a PR to update `clusters/cl01tl/api-versions.yaml` whenever cluster APIs or Kubernetes version drift.                                                   | Kubectl, yq, ntfy                                |
| **Prune Branches**             | `prune-branches.yaml`             | `schedule` (`0 6 * * 0`), `workflow_dispatch`                                  | Weekly automation that deletes stale `auto/*` and `tmp/*` branches older than 7 days (configurable) when they have no open pull request. Supports a `dry_run` dispatch input.                                                                                              | Python 3, Gitea API, ntfy                        |
| **Test Renovate**              | `test-renovate.yaml`              | `pull_request` (`renovate.json`, `test-renovate.yaml`)                         | Validates syntax, custom managers, regex managers, and package rules in `renovate.json` using `renovate-config-validator`. Only runs when Renovate configuration changes.                                                                                                  | Renovate, Node.js                                |
| **Test Mise**                  | `test-mise.yaml`                  | `pull_request` (`.mise/**`, `mise.toml`, `pyproject.toml`, `test-mise.yaml`)   | Continuous validation for Bash (ShellCheck, BATS) and Python (Ruff, pytest) `.mise` tasks and libraries.                                                                                                                                                                   | ShellCheck, BATS, Ruff, pytest                   |
| **Test Workflow**              | `test-workflow.yaml`              | `pull_request` (`.gitea/workflows/**`, `test-workflow.yaml`)                   | Continuous linting and validation of Gitea Actions YAML workflow definitions using arbitre.                                                                                                                                                                                | arbitre                                          |
| **Prettier**                   | `prettier.yaml`                   | `pull_request`                                                                 | Enforces code and configuration formatting across YAML, JSON, and Markdown files.                                                                                                                                                                                          | Prettier                                         |
| **Renovate**                   | `renovate.yaml`                   | `schedule`, `push` (`main`), `workflow_dispatch`                               | Self-hosted Renovate runner checking upstream container images, Helm charts, and dependencies.                                                                                                                                                                             | Renovate                                         |

---

### Chart Validation Pipeline (`test-chart.yaml`)

Every pull request that modifies a Helm chart under `clusters/cl01tl/helm/` triggers a strict multi-stage validation matrix:

1. **Change Detection (`mise run gitea:detect-helm`)**:
    - Determines the exact subset of charts modified in the PR relative to the base branch.
    - Outputs a dynamic JSON execution matrix so tests run only for affected charts.
2. **Chart Linting (`mise run check-chart --step lint`)**:
    - Executes `helm lint` against the chart and its dependencies.
3. **Template Rendering (`mise run check-chart --step render`)**:
    - Generates raw Kubernetes manifests from the chart values, resolving cluster API versions and custom CRD definitions.
4. **Harbor Cache Validation & Warming (`mise run gitea:harbor-warm`)**:
    - Parses all container image references in the rendered templates.
    - Ensures images use pinned digests (`tag@sha256:...`) pointing to `harbor.alexlebens.dev`.
    - Uses `crane` to pre-warm the internal Harbor pull-through cache and comments on the PR with image warming status.
5. **Security Scanning (`mise run check-chart --step trivy`)**:
    - Evaluates rendered manifests against Aqua Security misconfiguration rules (Trivy).
    - Enforces cluster security baselines, checking for privilege escalation, seccomp profiles, and capability drops.
    - Consults both global `.trivyignore` and chart-level `.trivyignore` rules for approved exemptions.
6. **Schema Validation (`mise run check-chart --step kubeconform`)**:
    - Validates all manifests against the target Kubernetes version schema (`KUBECONFORM_VERSION: 0.8.0`) and custom CRD schemas.
    - Caches cluster CRD schemas dynamically based on a SHA256 fingerprint of the cluster's `/openapi/v3` discovery schema index, automatically busting cache when CRD specs or cluster API versions change.
7. **ArgoCD Diff Inspection (`mise run gitea:argocd-diff`)**:
    - Compares the rendered template against the live ArgoCD application state and posts a formatted diff directly to the PR comment thread.

---

### Secret Management & Runner Authentication

To keep workflows secure and avoid storing static API tokens or cloud credentials in repository secrets:

- **OpenBao Kubernetes Auth**: Workflows needing sensitive credentials (such as OpenTofu S3 and Harbor provisioning) call `mise run tofu:fetch-secrets` (`.mise/tasks/tofu/fetch-secrets`).
- **Projected ServiceAccount Tokens**: The runner pod receives a short-lived projected token with audience `openbao` mounted from Kubernetes (`/var/run/secrets/kubernetes.io/serviceaccount/token`).
- **In-Tofu Secret Reads**: The script authenticates against OpenBao via `/v1/auth/kubernetes/login` using the `gitea-runner` role and exports a masked `TF_VAR_openbao_token`. Each OpenTofu stack then reads its own secrets directly from OpenBao through the `vault` provider.

---

### GitOps Synchronization Flow

```mermaid
sequenceDiagram
    autonumber
    actor Developer
    participant Gitea as Gitea PR
    participant Actions as Gitea Actions
    participant InfraRepo as infrastructure (main)
    participant ManifestRepo as infrastructure-manifests (manifests)
    participant Argo as ArgoCD

    Developer->>Gitea: Opens PR with Helm Chart changes
    Gitea->>Actions: Triggers test-helm.yaml
    Actions-->>Gitea: Posts Harbor Cache & ArgoCD Diff comments
    Developer->>Gitea: Merges PR into main
    Gitea->>InfraRepo: Commits changes to main
    Gitea->>Actions: Triggers render-manifests.yaml
    Actions->>Actions: Renders all charts to static manifests
    Actions->>ManifestRepo: Commits split YAMLs to manifests branch
    Argo->>ManifestRepo: Detects new commit on manifests branch
    Argo->>Argo: Reconciles live cluster state
```
