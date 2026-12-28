---
title: Docs
description: Mise setup, local Zensical dev server, sync tasks, and validation workflows for the docs repository
icon: material/book-open-variant
---

<h1 align="center">Docs — Mise Guide</h1>

</br>

[Repository](https://gitea.alexlebens.dev/alexlebens/docs){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Mise Docs](https://mise.jdx.dev/){ .md-button }

Reference for using [mise](https://mise.jdx.dev/) in the `docs` repository, covering tool setup, running the local Zensical development server, synchronizing automated documentation, and running the validation and test suite.

> [!TIP]
> You can run `docs` tasks from inside `docs/` with `mise run <task>`, or from anywhere using the global `mrd <task>` alias if configured. Run `mise tasks` to list all available tasks.

---

## 1. Initial Setup

Install the pinned toolchain (`python`, `uv`, `lychee`, `ruff`, `shellcheck`, `arbitre`, `bats`, `trivy`, `caddy`, `prettier`) and sync Python dependencies:

```bash
cd ~/projects/docs
mise install
uv sync
```

---

## 2. Local Development Server Workflow

Start the live-reloading Zensical development server on `http://localhost:8000`:

```bash
mise run serve
```

To build the static site with strict validation (`zensical build --strict`) and serve the compiled output locally with Caddy on `http://localhost:8000`:

```bash
# Build static site only (outputs to site/)
mise run build

# Build and serve static output via Caddy
mise run serve:caddy
```

---

## 3. Documentation Sync Workflows

Several sections across the site (`## Deployed Resources`, `## Schedules & Backups`, `## Guides`, `## Sources`, and schedule tables) are generated from `infrastructure/` and `infrastructure-manifests/`. Always run the sync tasks rather than editing generated blocks by hand:

```bash
# Sync all application docs, versions, endpoints, and deployed resources
mise run sync:docs

# Sync a specific application only
mise run sync:docs <app>

# Sync backup/job schedules, daily/weekly tables, and Grafana JSON
mise run sync:schedules

# Run both sync:docs and sync:schedules
mise run sync:all
```

---

## 4. Testing & Validation Workflows

### Standard Documentation Change Check

After editing markdown pages, validate parity, build the static site, and check all internal links:

```bash
mise run check:docs
mise run build
mise run check:links
```

> [!NOTE]
> `check:links` scans the built HTML in `site/` offline with `lychee`. Pass `--build` to automatically build `site/` if it does not exist yet:
>
> ```bash
> mise run check:links --build
> ```

### Full Validation & Test Suite

When modifying `.mise/` scripts, Python libraries, or Gitea Actions workflows, run the full check suite and Bats tests:

```bash
# Run all checks (docs parity, ruff, arbitre, build, lychee, trivy)
mise run check:all

# Run Bats test suite for .mise tasks and libraries
mise run test
```

### Individual Check Tasks

| Command                    | Description                                                                 |
| :------------------------- | :-------------------------------------------------------------------------- |
| `mise run check:docs`      | Validate application doc parity, `Chart.yaml` home URLs, and relative links |
| `mise run build`           | Build static site with `uv run zensical build --strict`                     |
| `mise run check:links`     | Check built HTML in `site/` for broken links (`lychee --offline`)           |
| `mise run check:python`    | Lint and format-check `.mise/` Python scripts with `ruff`                   |
| `mise run check:workflows` | Validate `.gitea/workflows/` YAML files with `arbitre`                      |
| `mise run check:trivy`     | Scan repository filesystem with `trivy`                                     |
| `mise run test`            | Run `bats .mise/tests/bash/`                                                |
