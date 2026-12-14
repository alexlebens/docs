---
name: docs-authoring
description: Standards, automation workflows, and section templates for authoring and maintaining markdown pages in the docs repository (Zensical).
---

# Documentation Authoring & Maintenance Workflow

This skill governs creating, updating, and validating documentation in [`docs/`](file:///workspace/docs) (built with [Zensical](https://zensical.org)).

---

## 1. Automation First (Never Hand-Edit Managed Sections)

Several sections across the documentation site are managed by automation tasks in `.mise/tasks/`. **Never manually edit** script-managed blocks; run the corresponding `mise` task first (from `docs/` via `mise run <task>`, or `mise -C /workspace/docs run <task>`):

| Task                 | Command (`docs/`)             | What It Manages                                                                                                                                                                                                                                                                                                            |
| :------------------- | :---------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`sync:docs`**      | `mise run sync:docs [app...]` | Updates application header buttons, `## Deployed Resources` (via `.mise/lib/extract_resources.py` reading `infrastructure-manifests/`), `## Guides`, and `## Sources` across `docs/Applications/cl01tl/*.md`. Also scaffolds missing app pages from `.mise/lib/_template.md` and archives orphaned app docs to `archive/`. |
| **`sync:schedules`** | `mise run sync:schedules`     | Parses cron schedules across `infrastructure/clusters/` and `infrastructure/hosts/`, updates `## Schedules & Backups` in application pages, and regenerates `docs/Infrastructure/Schedule/{daily.md,weekly.md,schedules.json}`.                                                                                            |
| **`sync:all`**       | `mise run sync:all`           | Runs both `sync:docs` and `sync:schedules`.                                                                                                                                                                                                                                                                                |

### Maintaining the Automation Scripts

If upstream changes in `infrastructure/` or `infrastructure-manifests/` (such as a new Operator CRD, workload kind, or backup schedule tier) cause a script to miss resources or format improperly:

- Update [`.mise/lib/extract_resources.py`](../../lib/extract_resources.py) for `## Deployed Resources` extraction.
- Update [`.mise/tasks/sync/docs`](../../tasks/sync/docs) for `## Sources`, `## Guides`, or endpoint discovery.
- Update [`.mise/tasks/sync/schedules`](../../tasks/sync/schedules) for `## Schedules & Backups` or schedule classification.

---

## 2. Page Layouts by Section (Read Only When Applicable)

Every markdown page in `docs/docs/` follows a section-specific structure, frontmatter schema, and visual layout. To preserve token efficiency, inspect only the reference file matching the section you are authoring or updating:

| Documentation Section                                      | Path Pattern                                    | Reference Template                                                         |
| :--------------------------------------------------------- | :---------------------------------------------- | :------------------------------------------------------------------------- |
| **Kubernetes Applications (`cl01tl`)**                     | `docs/Applications/cl01tl/<app>.md`             | [references/application-k8s.md](references/application-k8s.md)             |
| **Host Applications (`ps02sn`, `ps10rp`, `pd05wd`, etc.)** | `docs/Applications/<host>/<app>.md`             | [references/application-host.md](references/application-host.md)           |
| **Hardware & Devices**                                     | `docs/Hardware/**/<device>.md`                  | [references/hardware.md](references/hardware.md)                           |
| **Helm Charts**                                            | `docs/Helm Charts/<chart>.md`                   | [references/helm-chart.md](references/helm-chart.md)                       |
| **Infrastructure Architecture & Config**                   | `docs/Infrastructure/Configuration/<topic>.md`  | [references/infrastructure-config.md](references/infrastructure-config.md) |
| **Infrastructure Plans**                                   | `docs/Infrastructure/Plans/<plan>.md`           | Follow existing plan pages and sync with Kaneo (`kaneo` skill §3)          |
| **Guides & Runbooks (SOPs)**                               | `docs/Guides/<Category>/<guide>.md`             | [references/guide.md](references/guide.md)                                 |
| **Code Snippets & Section Indexes**                        | `docs/Code Snippets/<topic>.md` & `**/index.md` | [references/snippets-and-indexes.md](references/snippets-and-indexes.md)   |

---

## 3. Global Markdown & Zensical Conventions

- **YAML Frontmatter**: Every page requires `title`, `description` (except bare index pages), and `icon` (using `simple/<brand>`, `material/<icon>`, or `lucide/<icon>`).
- **Archived Plans**: For completed plans under `docs/Infrastructure/Plans/`, keep the original file path and set `status: archived` (with optional `completed: YYYY-MM-DD`) in YAML frontmatter to automatically render the sidebar archive badge and top-of-page archive banner.
- **Centered Hero Header**: Standard content pages use `<h1 align="center"><Title></h1>` followed by a `<figure markdown="span">` block (with `{ width="300" loading=lazy .no-image-shadow }` and `<figcaption>`) and `</br>`.
- **Light/Dark Logos**: When both light and dark variants exist in `docs/images/logos/`, include both with `#only-light` and `#only-dark` hash suffixes.
- **Buttons**: Wrap action links in `<div align="center">` using `<a href="..." class="md-button md-button--grafana">Grafana Dashboard</a>`, `md-button--app`, or `md-button--primary`.
- **Admonitions**: Both GitHub-style alerts (`> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`) and Python-Markdown admonitions (`!!! note "Title"`) are supported; prefer GitHub-style alerts in architecture/guide docs.
- **Mermaid Diagrams**: Use fenced ` ```mermaid ` blocks (`flowchart TD`, `sequenceDiagram`) to illustrate topology and control flows.
- **Formatting**: Markdown files use 4-space indentation for nested lists/tabs per `.prettierrc.yaml`.

---

## 4. Validation Sequence

Before finishing documentation or script changes, run the validation tasks from `docs/`:

```bash
# Validate app doc parity, Chart.yaml home URLs, and relative links
mise run check:docs

# Build static site with strict validation
mise run build

# Check for broken links across generated HTML
mise run check:links

# When modifying .mise scripts or workflows
mise run check:python
mise run check:workflows
mise run test
```
