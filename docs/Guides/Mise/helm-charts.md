---
title: Helm Charts
description: Mise setup, chart-testing, documentation generation, and test workflows for helm-charts
icon: simple/helm
---

<h1 align="center">Helm Charts — Mise Guide</h1>

</br>

[Repository](https://gitea.alexlebens.dev/alexlebens/helm-charts){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Mise Docs](https://mise.jdx.dev/){ .md-button }

Reference for using [mise](https://mise.jdx.dev/) in the `helm-charts` repository, covering chart validation (`chart-testing`, `helm lint`, `kubeconform`, `trivy`), `helm-docs` generation, and Bats testing.

---

## 1. Initial Setup

Install the pinned toolchain (`helm`, `chart-testing`, `helm-docs`, `kubeconform`, `trivy`, `bats`, `shellcheck`, `arbitre`, etc.) and required Helm plugins (`cm-push`, `unittest`):

```bash
cd ~/projects/helm-charts
mise install
mise run helm:plugins
```

Run `mise tasks` to list all available tasks.

---

## 2. Chart Validation & Helm Workflows

### Single-Chart Validation

Validate a chart using the same pipeline as the CI `test-charts` workflow:

```bash
# Run all steps (repos -> build -> lint -> ct -> trivy -> kubeconform)
mise run check-chart <chart-name>

# Run a specific step only
mise run check-chart <chart-name> --step <repos|build|lint|ct|trivy|kubeconform|all>
```

### Multi-Chart Helm Tasks

| Command                 | Description                                                            |
| :---------------------- | :--------------------------------------------------------------------- |
| `mise run helm:plugins` | Install required Helm plugins (`cm-push`, `unittest`)                  |
| `mise run helm:repo`    | Discover and register Helm repositories required by chart dependencies |
| `mise run helm:dep`     | Build or update Helm chart dependencies                                |
| `mise run helm:lint`    | Lint Helm charts and run `helm unittest`                               |
| `mise run helm:build`   | Update repositories, build dependencies, and lint Helm charts          |

---

## 3. Documentation & Schema Generation

```bash
# Generate chart README.md files using helm-docs
mise run generate:docs

# Generate JSON schemas from upstream CRDs using openapi2jsonschema
mise run schemas:generate
```

---

## 4. Checks & Testing Workflows

```bash
# Run Bats test suite for .mise tasks and libraries
mise run test

# Run chart-testing (ct lint) against charts
mise run check:chart

# Validate rendered chart manifests against schemas with kubeconform
mise run check:kubeconform

# Scan rendered Helm chart manifests with Trivy
mise run check:trivy

# Validate Gitea Actions workflows with arbitre
mise run check:workflows
```

> [!NOTE]
> Tasks prefixed with `gitea:` (`gitea:detect-charts`, `gitea:release-chart`) are intended for Gitea Actions CI/CD workflows.
