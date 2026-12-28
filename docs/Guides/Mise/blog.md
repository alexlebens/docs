---
title: Blog
description: Mise setup, Astro dev server, formatting, and testing workflows for the blog repository
icon: simple/astro
---

<h1 align="center">Blog — Mise Guide</h1>

</br>

[Repository](https://gitea.alexlebens.dev/alexlebens/blog){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Mise Docs](https://mise.jdx.dev/){ .md-button }

Reference for using [mise](https://mise.jdx.dev/) in the `blog` repository, covering tool setup, running the local Astro development server, formatting, and running the validation and test suite.

---

## 1. Initial Setup

Install the pinned toolchain (`bun`, `lychee`, `shellcheck`, `arbitre`, `bats`, `trivy`) and Node/Bun dependencies:

```bash
cd ~/projects/blog
mise install
bun install
```

Run `mise tasks` at any time to list all available tasks.

---

## 2. Local Development Server Workflow

Start the local Astro development server with hot module replacement:

```bash
mise run dev
```

To build the production bundle (`dist/`) and preview the compiled site locally:

```bash
# Build production static site
mise run build

# Preview built production site locally
mise run preview
```

> [!TIP]
> If you hit stale cache or dependency issues, `package.json` also provides `bun run full-dev` and `bun run full-preview`, which clean `dist/`, `node_modules/`, and `.astro/`, reinstall dependencies, build, and start the server.

---

## 3. Formatting & Asset Helpers

```bash
# Format all source and markdown/MDX files with Prettier
mise run format

# Compress large image assets using Sharp
mise run compress:images

# Calculate Map SVG bounding coordinates
mise run map:size
```

---

## 4. Testing & Validation Workflows

### Standard Pre-PR Check

Before pushing changes or opening a pull request, run the full validation suite:

```bash
mise run check:all
```

`check:all` executes `check:format`, `check:lint`, `check:astro`, `build`, `check:links`, `check:workflows`, and `check:trivy` in sequence.

### Link Checking & Bats Tests

```bash
# Check built HTML in dist/client/ for broken links (requires prior build, or pass --build)
mise run check:links --build

# Run Bats test suite for .mise tasks and libraries
mise run test
```

### Individual Check Tasks

| Command                    | Description                                                 |
| :------------------------- | :---------------------------------------------------------- |
| `mise run check:format`    | Verify formatting with Prettier (`bun run format:check`)    |
| `mise run check:lint`      | Run ESLint across `src/` (`bun run lint`)                   |
| `mise run check:astro`     | Typecheck Astro and TypeScript components (`bun run check`) |
| `mise run build`           | Build production site (`bun run build`)                     |
| `mise run check:links`     | Check built HTML in `dist/client/` with `lychee --offline`  |
| `mise run check:workflows` | Validate Gitea Actions workflows with `arbitre`             |
| `mise run check:trivy`     | Scan repository filesystem with `trivy`                     |
| `mise run test`            | Run `bats .mise/tests/bash/`                                |
