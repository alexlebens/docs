# Agent Guidelines (Docs)

- **Git & State**: Read-only git (`status`, `diff`, `log`). Never edit `site/` directly. Use `/workspace/tmp/` for scratch files.
- **Rules & Skills**: Follow `.agents/rules/docs-core.md`. Load `docs-authoring` skill for page layouts and modular templates (`references/`).
- **Automation**: Sync managed sections via `mise run sync:docs [app]` (requires `MANIFESTS_DIR` / `infrastructure-manifests/`, which is host-only unless provided) or `mise run sync:schedules`; never hand-edit generated blocks. Update `.mise/lib/extract_resources.py` or `.mise/tasks/sync/*` for new upstream schemas.
- **Validation**: Format modified files with Prettier (`mise x node@26.15.1 -- prettier --write <files>` and `prettier --check <files>` so markdown and YAML conform to `.prettierrc.yaml`), then run `mise run check:docs`, `mise run build`, and `mise run check:links` (`mise run check:all` / `test` for `.mise/` or `.gitea/` changes).
