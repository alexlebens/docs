<div align="center">
  <img src="docs/images/documentation.svg" width="120" alt="Docs Logo" />
  <h1>Personal Documentation Site</h1>
  <p><em>Guides, configurations, reference architectures, and tooling for my infrastructure. Built with speed and automation in mind.</em></p>
</div>

---

This repository contains my personal documentation site, built using [Zensical](https://github.com/alexlebens/zensical). It serves as the central knowledge base for my Homelab, detailing applications, core infrastructure deployments, and homelab setup guides.

## Features

- **Automated Application Synchronization**: A custom Python script (`scripts/sync-app-versions.py`) automatically syncs application versions, ingress endpoints, and deployment sources directly from the main infrastructure repository, ensuring documentation is always accurate.
- **Automated Archiving**: Detects when applications are removed from the live infrastructure and seamlessly moves their documentation to an `archive/` folder, preventing the site from getting cluttered with orphaned apps.
- **Broken Link Detection**: Enforces documentation integrity via `lychee`, ensuring no dead links across the site.
- **Dockerized Builds**: Multi-stage `Dockerfile` to build and serve the static files via a lightweight web server.

## Prerequisites

To work with this project locally, you will need the following installed:

- **Python**: `>=3.14`
- **[uv](https://github.com/astral-sh/uv)**: Used for extremely fast dependency management and virtual environments.

## Local Development Setup

1. **Clone the repository:**

    ```bash
    git clone https://gitea.alexlebens.dev/alexlebens/docs
    cd docs
    ```

2. **Sync the environment using `uv`:**

    ```bash
    uv sync
    ```

3. **Serve the documentation locally:**
    ```bash
    # Starts a local development server with live-reloading
    uv run zensical serve
    ```
    The site should now be accessible locally at `http://localhost:8000`.

## Building for Production

To generate the static HTML files for the documentation site:

```bash
uv run zensical build
```

This will output the compiled static site content to the configured output directory (usually `site/`).

## Deployment & CI/CD

This project leverages **Gitea Actions** for continuous integration and delivery:

- **Automated Builds**: Pushes to the `main` branch trigger workflows that build the documentation.
- **Automated Sync**: A scheduled workflow frequently syncs the docs with the upstream infrastructure repository to keep app versions current.
- **Releases**: Managed automatically via `semantic-release`. Docker images are automatically built and published to Harbor and Gitea Container Registry on new releases.

## License

This project is open-source and licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.
