# Agent Guidelines (Docs)

- **Standards & Rules**: Always read and adhere to [`.agents/rules/docs-core.md`](.agents/rules/docs-core.md) before modifying documentation.
- **Cross-Repo Sync**: Ensure any changes to applications, charts, hosts, schedules, or architecture in sibling repos (`infrastructure/`, `helm-charts/`, `talos-config/`) are reflected here.
- **Automation First**: Never manually edit script-managed sections (`## Deployed Resources`, `## Schedules & Backups`, `## Guides`, `## Sources`, `daily.md`, `weekly.md`, `schedules.ics`, `schedules.json`). Run `uv run python scripts/sync_docs.py` (which uses `scripts/extract_resources.py` against `infrastructure-manifests/`) or `uv run python scripts/sync_schedules.py` when updating managed sections, and maintain the scripts when upstream schemas or layouts change.
- **Templates**: Follow [`.agents/rules/templates/app-doc-template.md`](.agents/rules/templates/app-doc-template.md) for application pages under `docs/Applications/cl01tl/`.
- **Validation**: Verify zero broken links (`lychee`) and build with `uv run zensical build`.
