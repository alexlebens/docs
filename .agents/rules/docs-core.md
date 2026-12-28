# Documentation Standards

- Reflect all `infrastructure/`, `helm-charts/`, and `talos-config/` changes (apps, charts, hosts, hardware, schedules) in `docs/`.
- Never hand-edit generated sections (`## Deployed Resources`, `## Schedules & Backups`, `## Guides`, `## Sources`, `daily.md`, `weekly.md`, `schedules.json`). Run `mise run sync:docs [app]` or `mise run sync:schedules` before manual prose edits, only when modifying managed targets.
- Update `.mise/lib/extract_resources.py`, `.mise/tasks/sync/docs`, or `.mise/tasks/sync/schedules` when introducing new CRDs, workloads, or schedule types instead of manual workarounds.
- Load the `docs-authoring` skill when creating, restructuring, or templating documentation pages.
- Format modified files with Prettier (`mise x node@26.15.1 -- prettier --write <files>` and `prettier --check <files>`) so markdown and YAML conform to `.prettierrc.yaml`.
- Validate changes with `mise run check:docs`, `mise run build`, and `mise run check:links` (plus `check:python`, `check:workflows`, and `test` when modifying `.mise/` or `.gitea/`).
