<div align="center">
  <img src="docs/images/favicon.svg" width="120" alt="Docs Logo" />
  <h1>Personal Documentation Site</h1>
  <p><em>Guides, configurations, reference architectures, and tooling for my infrastructure. Built with speed and automation in mind.</em></p>
</div>

---

This repository contains my personal documentation site, built using [Zensical](https://github.com/alexlebens/zensical). It serves as the central knowledge base for my Homelab, detailing applications, core infrastructure deployments, and homelab setup guides.

## Features

- **Automated Application Synchronization**: Custom Python tasks (`.mise/tasks/sync/docs` and `.mise/tasks/sync/schedules`) automatically sync application versions, ingress endpoints, deployed resources, deployment sources, schedules, and more directly from the main `infrastructure` and `infrastructure-manifests` repositories.
- **Automated Archiving**: Detects when applications are removed from the live infrastructure and seamlessly moves their documentation to an `archive/` folder, preventing the site from getting cluttered with orphaned apps.
- **Broken Link Detection**: Enforces documentation integrity via `lychee`, ensuring no dead links across the site.
- **Mise Task Automation**: Unified tool version management and task execution via `mise.toml` and `.mise/tasks/`.
- **Dockerized Builds**: Multi-stage `Dockerfile` to build and serve the static files via a lightweight web server.

## Prerequisites

To work with this project locally, you will need the following installed:

- **[mise](https://mise.jdx.dev/)**: Manages tool versions (`python`, `uv`, `lychee`, `ruff`, `shellcheck`, `jactionlint`, `bats`, `trivy`) and runs project tasks.
- **[uv](https://github.com/astral-sh/uv)**: Used for fast Python dependency management and virtual environments.

## Local Development & Tasks

1. **Install tools and sync the Python environment:**

    ```bash
    mise install
    uv sync
    ```

2. **Serve the documentation locally:**

    ```bash
    # Starts a local development server with live-reloading on http://localhost:8000
    mise run serve
    ```

3. **Available `mise` tasks (`mise tasks` or globally via `mrd <task>`):**
    - `mise run serve` — Start local Zensical dev server (`http://localhost:8000`)
    - `mise run build` — Build static documentation site with `--strict` validation
    - `mise run sync:docs [app...]` — Sync application versions, buttons, deployed resources, guides, and sources
    - `mise run sync:schedules` — Sync backup/job schedules, tables, iCal feed, and Grafana JSON
    - `mise run sync:all` — Run both `sync:docs` and `sync:schedules`
    - `mise run check:docs` — Validate app doc parity, `Chart.yaml` home links, and relative links
    - `mise run check:links` — Check built static site for broken links using `lychee`
    - `mise run check:python` — Lint and format-check Python scripts with `ruff`
    - `mise run check:workflows` — Validate Gitea Actions workflows with `jactionlint`
    - `mise run check:trivy` — Scan repository filesystem with `trivy`
    - `mise run check:all` — Run the full validation suite
    - `mise run test` — Run BATS test suite for `.mise` tasks and libraries

## Deployment & CI/CD

This project leverages **Gitea Actions** for continuous integration and delivery:

- **Automated Builds & Checks (`test-build.yaml`, `test-mise.yaml`, `test-python-scripts.yaml`, `test-workflows.yaml`)**: Pull requests and pushes to `main` validate the site build, links, scripts, and security scans.
- **Automated Sync (`scripts.yaml`)**: Scheduled workflow syncs docs and schedules with the upstream `infrastructure` repository.
- **Releases (`release-image.yaml`)**: Managed automatically via `semantic-release`. Docker images are automatically built and published to Harbor and Gitea Container Registry on new releases.

## License

This project is open-source and licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.
