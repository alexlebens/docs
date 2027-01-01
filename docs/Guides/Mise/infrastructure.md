---
title: Infrastructure
description: Mise setup, Helm chart validation, Kubernetes diagnostics, OpenTofu, and test workflows for infrastructure
icon: simple/kubernetes
---

<h1 align="center">Infrastructure — Mise Guide</h1>

</br>

[Repository](https://gitlab.alexlebens.dev/homelab/infrastructure){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Mise Docs](https://mise.jdx.dev/){ .md-button }

Reference for using [mise](https://mise.jdx.dev/) in the `infrastructure` repository, covering Helm chart scaffolding and validation, Kubernetes cluster diagnostics, OpenTofu plans, host deployments, and testing.

> [!NOTE]
> `CLUSTER` defaults to `cl01tl` in `mise.toml`. Override it per command with `CLUSTER=<name> mise run <task>` when targeting another cluster.

---

## 1. Initial Setup

Install the pinned toolchain (`argocd`, `helm`, `kubectl`, `kubeconform`, `opentofu`, `trivy`, `yq`, `jq`, `uv`, `bats`, etc.):

```bash
cd ~/projects/infrastructure
mise install
```

Run `mise tasks` to see all available tasks.

---

## 2. Helm Chart Workflows

### Scaffolding & Validating a Chart

```bash
# Scaffold a new chart from .helm-starters/app-template
mise run new-chart <name> [namespace]

# Run full chart validation (repos -> build -> lint -> render -> trivy -> kubeconform)
mise run check-chart <chart-name-or-path>

# Run a single validation step
mise run check-chart <chart-name-or-path> --step <repos|build|lint|render|trivy|kubeconform|all>

# Shortcut to render chart templates only
mise run render <chart-name-or-path>
```

### Cluster-Wide Helm Tasks

| Command                | Description                                                            |
| :--------------------- | :--------------------------------------------------------------------- |
| `mise run helm:repo`   | Discover and register Helm repositories required by chart dependencies |
| `mise run helm:dep`    | Build or update Helm chart dependencies                                |
| `mise run helm:lint`   | Lint Helm charts in the target cluster                                 |
| `mise run helm:build`  | Update repositories, build dependencies, and lint Helm charts          |
| `mise run helm:render` | Render Helm chart templates to individual manifest files               |

---

## 3. Kubernetes & Application Diagnostics

| Command                                 | Description                                                                 |
| :-------------------------------------- | :-------------------------------------------------------------------------- |
| `mise run kube:status`                  | Inspect namespace pod health, running images, and resource allocation       |
| `mise run kube:get-images`              | List unique container images in a namespace (or all namespaces)             |
| `mise run kube:resource-capacity`       | Display pod CPU/memory requests and utilization in a namespace              |
| `mise run kube:api-versions`            | Fetch cluster API versions, kinds, and fingerprint for Helm                 |
| `mise run kube:crd-hash`                | Calculate SHA256 hash of cluster OpenAPI v3 schema index                    |
| `mise run kube:generate-schemas`        | Extract cluster CRD definitions and generate JSON schemas for `kubeconform` |
| `mise run app:cnpg-reset`               | Interactively inspect and reset failing CloudNativePG pods and PVCs         |
| `mise run app:cnpg-remediator`          | Trigger an on-demand CNPG remediator CronJob run and stream logs            |
| `mise run app:openbao-unseal`           | Encrypt/decrypt age-protected Shamir keys and unseal OpenBao pods           |
| `mise run app:rebalance-backups`        | Rebalance and stagger VolSync, Postgres, and S3 backup schedules            |
| `mise run app:tofu-adopt-garage-bucket` | Adopt pre-existing Garage S3 buckets into OpenTofu remote state             |

---

## 4. OpenTofu & Host Operations

```bash
# Authenticate to OpenBao via Kubernetes SA token and export TF_VAR_openbao_token
mise run tofu:fetch-secrets

# Run OpenTofu plan
mise run tofu:plan

# Deploy or update a Docker Compose stack on a remote host via SSH
mise run host:deploy-compose

# Update Komodo Periphery on systemd-managed hosts via SSH
mise run host:update-periphery
```

---

## 5. Testing & Validation Workflows

### Running Tests

```bash
# Run all Python and Bats tests (runs check:python -> pytest -> bats)
mise run test

# Run Bats or Python tests individually
mise run test:bash
mise run test:python

# Watch .mise/ and re-run Bats tests on file changes
mise run test:watch
```

### Linting & Security Checks

| Command                      | Description                                                          |
| :--------------------------- | :------------------------------------------------------------------- |
| `mise run check:bash`        | Lint Bash tasks and libraries with `shellcheck`                      |
| `mise run check:python`      | Lint and format-check Python tasks, libraries, and tests with `ruff` |
| `mise run check:prettier`    | Check formatting of repository files with `prettier --check .`       |
| `mise run check:workflows`   | Lint GitLab CI config (CI Lint API in CI, `yq` syntax locally)       |
| `mise run check:docker`      | Validate, lint (`dclint`), and Trivy-scan a Docker Compose directory |
| `mise run check:tofu`        | Format-check, validate, and Trivy-scan OpenTofu configurations       |
| `mise run check:kubeconform` | Validate rendered Helm manifests using `kubeconform`                 |
| `mise run check:kubectl`     | Perform server-side Kubernetes API dry-run validation                |
| `mise run check:trivy`       | Scan rendered Helm manifests with `trivy`                            |

> [!NOTE]
> Tasks prefixed with `ci:` (`ci:argocd-diff`, `ci:detect-*`, `ci:harbor-warm`, `ci:mr`, `ci:prepare-manifest-pr`, `ci:release-models`, `ci:sync-kargo-projects`, `ci:test-chart`) are designed for GitLab CI pipelines (`.gitlab-ci.yml`). The former `gitea:` task prefix no longer exists.
