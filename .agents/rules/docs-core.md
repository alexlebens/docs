# Documentation Standards & Guidelines

This rule outlines the governance, automation requirements, and standards for maintaining the personal documentation site in [docs/](file:///Users/alexlebens/projects/docs) (built with [Zensical](https://github.com/alexlebens/zensical)).

---

## 1. Governance & Cross-Repo Sync

- **Sibling Repo Requirement**: Any addition, modification, or removal of an application or chart in [infrastructure/clusters/cl01tl/helm/](file:///Users/alexlebens/projects/infrastructure/clusters/cl01tl/helm/) or [helm-charts/](file:///Users/alexlebens/projects/helm-charts/) **must** be reflected in [docs/docs/Applications/cl01tl/](file:///Users/alexlebens/projects/docs/docs/Applications/cl01tl/).
- **Automation First & Script Maintenance**: Always defer to using and maintaining an automation script whenever one is available for a documentation section. Never manually hand-edit sections that are script-managed. If changes to upstream infrastructure, schemas, or directory layouts cause a script to miss resources or format incorrectly, actively update and maintain the script rather than performing manual workarounds.
- **Targeted Script Execution**: Do not run the docs scripts (`sync_docs.py`, `sync_schedules.py`) on every single iteration or task. Only invoke them when making updates to sections or applications they explicitly manage, and run them _first_ before making further documentation edits.
- **Resource & Metadata Synchronization**:
    - Running [docs/scripts/sync_docs.py](file:///Users/alexlebens/projects/docs/scripts/sync_docs.py) updates app buttons, `## Deployed Resources` (via [docs/scripts/extract_resources.py](file:///Users/alexlebens/projects/docs/scripts/extract_resources.py) reading rendered manifests from `infrastructure-manifests/clusters/cl01tl/manifests/`), `## Guides`, and `## Sources` across `docs/docs/Applications/cl01tl/*.md`:
        ```bash
        cd docs && uv run python scripts/sync_docs.py
        ```
    - **Maintain the Script**: When introducing new Operator CRDs or workload kinds in `infrastructure-manifests/`, update [docs/scripts/extract_resources.py](file:///Users/alexlebens/projects/docs/scripts/extract_resources.py) so compute requests, storage, connectivity, database/cache, auth, and observability resources are accurately extracted.
- **Schedule Synchronization**:
    - Never manually hand-edit schedule tables or calendar files. Always run the synchronization script from the `docs/` directory:
        ```bash
        cd docs && uv run python scripts/sync_schedules.py
        ```
    - Running [docs/scripts/sync_schedules.py](file:///Users/alexlebens/projects/docs/scripts/sync_schedules.py) parses all schedules across `infrastructure/` (`clusters/` and `hosts/`), updates the `## Schedules & Backups` tables in each application markdown doc, and regenerates:
        - [daily.md](file:///Users/alexlebens/projects/docs/docs/Infrastructure/Schedule/daily.md) & [weekly.md](file:///Users/alexlebens/projects/docs/docs/Infrastructure/Schedule/weekly.md)
        - [schedules.ics](file:///Users/alexlebens/projects/docs/docs/Infrastructure/Schedule/schedules.ics) (iCal calendar feed)
        - [schedules.json](file:///Users/alexlebens/projects/docs/docs/Infrastructure/Schedule/schedules.json) (Grafana annotations feed)
    - **Maintain the Script**: When adding new schedule kinds, custom CronJobs, S3 backup tiers, or altering Helm chart layouts, actively update and maintain [docs/scripts/sync_schedules.py](file:///Users/alexlebens/projects/docs/scripts/sync_schedules.py) (e.g., regex patterns in `find_schedules()` and category rules in `get_function_name()`).
- **Link Integrity**: Docs CI enforces zero broken links via `lychee`. All relative markdown links and external URLs must be valid and testable.
- **Local Testing**:
    ```bash
    cd docs
    uv sync
    uv run zensical serve    # Local dev server on http://localhost:8000
    uv run zensical build    # Static build validation
    ```

---

## 2. Application Page Template

When creating or updating application documentation in `docs/docs/Applications/cl01tl/<app>.md`, read and adhere strictly to the standardized format, frontmatter, and component tables defined in:
👉 [templates/app-doc-template.md](file:///Users/alexlebens/projects/docs/.agents/rules/templates/app-doc-template.md)

---

## 3. Related Files & Directories

- Docs Root: [docs/](file:///Users/alexlebens/projects/docs)
- Reference Template: [templates/app-doc-template.md](file:///Users/alexlebens/projects/docs/.agents/rules/templates/app-doc-template.md)
- Docs & Resource Sync Scripts: [docs/scripts/sync_docs.py](file:///Users/alexlebens/projects/docs/scripts/sync_docs.py) & [docs/scripts/extract_resources.py](file:///Users/alexlebens/projects/docs/scripts/extract_resources.py)
- Schedule Sync Script: [docs/scripts/sync_schedules.py](file:///Users/alexlebens/projects/docs/scripts/sync_schedules.py)
- Application Docs: [docs/docs/Applications/cl01tl/](file:///Users/alexlebens/projects/docs/docs/Applications/cl01tl/)
- Schedule Indexes: [docs/docs/Infrastructure/Schedule/](file:///Users/alexlebens/projects/docs/docs/Infrastructure/Schedule/)
- Workspace Guidelines: [AGENTS.md](file:///Users/alexlebens/projects/AGENTS.md)
