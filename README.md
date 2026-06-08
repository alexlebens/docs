# Personal Documentation Site

This repository contains my personal documentation site, built using [Zensical](https://github.com/alexlebens/zensical).

## Prerequisites

To work with this project locally, you will need the following tools installed:

- **Python**: `>=3.14`
- **[uv](https://github.com/astral-sh/uv)**: Used for fast dependency management and virtual environments.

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
   # Use the configured tool (Zensical) to serve the site
   uv run zensical serve
   ```
   The site should now be accessible locally (usually at `http://localhost:8000`).

## Building

To generate the static HTML files for the documentation site:

```bash
uv run zensical build
```

This will output the compiled static site content to the configured output directory (e.g., `site/`).

## Deployment & CI/CD

This project uses **Gitea Actions** for continuous integration and delivery.

- **Automated Builds**: Pushes to the main branch trigger a workflow that builds the documentation.
- **Releases**: Managed automatically via `semantic-release`.
- **Docker**: The site is containerized for easy deployment. The multi-stage `Dockerfile` is used to build and serve the static files via a lightweight web server.

## License

This project is licensed under MIT, the terms are defined in the [LICENSE](LICENSE) file.
