---
title: Renovate Breaking-Change AI Review
description: Architecture and implementation plan for a Gitea Actions and GitLab CI workflow that detects breaking changes in Renovate PRs and queries Bifrost to evaluate impact against current homelab configuration
icon: material/robot-outline
---

<h1 align="center">Renovate Breaking-Change AI Review</h1>

<figure markdown="span">
  ![Gitea](/images/logos/gitea.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Automated CI workflow that flags Renovate updates with breaking changes and invokes Bifrost to compare upstream changelogs against active homelab configs.</figcaption>
</figure>

</br>

## Overview & Goal

- **Tracking:** [INF-119](https://kaneo.alexlebens.dev/homelab/task/INF-119/workflow-that-triggers-if-changelog-in-renovate-pr-has-break) (Kaneo)

Renovate automates container, Helm chart, and tool version bumps across the homelab, but reviewing release notes for breaking changes against active `values.yaml`, templates, and host compose configs is still manual.

This plan outlines a lightweight, forge-agnostic CI workflow (starting in [Gitea](../../Applications/cl01tl/gitea.md) Actions and portable to GitLab CI per the [GitLab & Kargo Migration Plan](gitlab-kargo-migration.md)) that:

1. Triggers automatically when a Renovate PR/MR contains breaking-change indicators in its release notes or is a major version bump.
2. Collects the upstream changelog alongside only the affected application's current configuration.
3. Sends a structured analysis request to **Bifrost** (OpenAI-compatible LLM gateway).
4. Posts or updates a single summary comment on the PR/MR identifying whether any breaking changes apply and what config edits are required.

```mermaid
flowchart LR
    Renovate["Renovate PR / MR<br/>(opened, edited, synchronize)"] --> Gate{"Bot Author +<br/>Breaking Keyword /<br/>Major Bump?"}
    Gate -->|"No"| Skip["Exit 0 (Skip)"]
    Gate -->|"Yes"| Hash{"Input Hash<br/>Changed?"}
    Hash -->|"No"| Skip
    Hash -->|"Yes"| Collect["Collect Context<br/>(Release Notes + PR Diff +<br/>App values.yaml / templates)"]
    Collect --> Bifrost["Bifrost AI Gateway<br/>(POST /v1/chat/completions)"]
    Bifrost --> Comment["Upsert PR / MR Comment<br/>(<!-- ai-breaking-check -->)"]
    Comment --> Label["Optional: Add<br/>breaking-change Label"]
```

> [!TIP]
> **Estimated Effort:** ~1–2 hours for a working v1 in Gitea Actions (one workflow YAML + a ~100-line Python helper script), plus ~1 hour for v2 enhancements such as upstream GitHub Release fallback fetching and automerge blocking.

---

## Workflow Design

### 1. Trigger & Gate

- **Events:** Trigger on `pull_request` (`types: [opened, edited, synchronize]`). Including `edited` is important because Renovate may populate or update release notes after initially opening the PR.
- **Author / Branch Filter:** Restrict execution to the Renovate bot account or branches matching `renovate/*`.
- **Detection Heuristics:** Match the PR body (case-insensitive) against a broader pattern than the literal word `"Breaking"` alone:
    - Keywords: `breaking`, `deprecated`, `removed`, `renamed`, `migration`, `incompatible`, `feat!:`, `fix!:`
    - Major version bumps detected from the Renovate PR title or package table (e.g., `v1.x -> v2.0`).

### 2. Context Assembly

Keep the LLM context focused and deterministic by scoping strictly to the changed application:

- **Changed Scope:** Run `git diff --name-only origin/main...HEAD` to identify modified directories (e.g., `clusters/cl01tl/helm/<app>/` or `hosts/<host>/<app>/`).
- **Config Snapshot:** Read the affected app's `Chart.yaml`, `values.yaml`, custom templates, or `compose.yaml`, plus the PR diff itself.
- **Release Notes:** Extract the Release Notes section from the Renovate PR body.
- **Exclusions:** Never include rendered manifests from `infrastructure-manifests/`, unrelated charts, or decrypted secrets.

### 3. Bifrost API Call & Output Contract

Send a `POST` request to Bifrost's OpenAI-compatible `/v1/chat/completions` endpoint using CI secrets sourced from [OpenBao](../../Applications/cl01tl/openbao.md) (`BIFROST_URL`, `BIFROST_API_KEY`, `BIFROST_MODEL`).

Instruct the model to return a concise, structured markdown response:

| Section                     | Purpose                                                                                             |
| :-------------------------- | :-------------------------------------------------------------------------------------------------- |
| **Verdict**                 | `Applies` / `Does Not Apply` / `Needs Manual Check`                                                 |
| **Impact Summary**          | Bulleted list of breaking changes from the changelog that match keys or features used in the config |
| **Affected Files & Keys**   | Exact file paths and YAML keys / environment variables impacted                                     |
| **Recommended Remediation** | Minimal YAML diff or migration steps required before merging                                        |

### 4. Idempotent PR Commenting

- Embed an HTML marker containing a SHA-256 hash of `(extracted_release_notes + pr_diff + config_snapshot)` in the PR comment:
    - Example: `<!-- ai-breaking-check:sha256=<hash> -->`
- Before calling Bifrost, query existing PR comments for the marker. If the hash matches, exit early without making an LLM request.
- When updating, edit the existing comment in place via the Gitea/GitLab API rather than posting duplicate comments.

---

## Gitea Actions vs. GitLab CI Portability

To stay aligned with [Workflows & Automation](../Configuration/workflows.md) and the planned [GitLab & Kargo Migration Plan](gitlab-kargo-migration.md), keep all logic inside a single Python script (e.g., `infrastructure/.gitea/scripts/renovate-breaking-check.py`) with a thin forge adapter for reading PR/MR metadata and upserting comments.

| Aspect                | Gitea Actions (Current)                                                                             | GitLab CI (Target)                                                                                                     |
| :-------------------- | :-------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------- |
| **Trigger**           | `on: pull_request: [opened, edited, synchronize]`                                                   | `rules: - if: '$CI_PIPELINE_SOURCE == "merge_request_event" && $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME =~ /^renovate\//'` |
| **PR/MR Body Access** | Available directly via `github.event.pull_request.body` or Gitea REST API                           | Fetched inside the job via GitLab REST API (`/api/v4/projects/:id/merge_requests/:iid`)                                |
| **Comment Upsert**    | Reuse `pr-gitea.py` or Gitea Issues Comments API (`/api/v1/repos/:owner/:repo/issues/:id/comments`) | GitLab MR Notes API (`/api/v4/projects/:id/merge_requests/:iid/notes`)                                                 |
| **Secret Injection**  | Projected K8s ServiceAccount token → [OpenBao](../../Applications/cl01tl/openbao.md)                | GitLab native OIDC `id_tokens:` → [OpenBao](../../Applications/cl01tl/openbao.md) JWT auth                             |

---

## Security & Edge-Case Mitigations

| Risk / Edge Case                       | Mitigation                                                                                                                                                                                                                               |
| :------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Prompt injection via changelogs**    | Upstream release notes are untrusted input. Isolate the job with least privilege: read-only repo checkout, PR-comment-only token, and no cluster/vault write credentials. Wrap changelog text in explicit data delimiters in the prompt. |
| **Rebase & edit spam**                 | Renovate frequently edits PRs on rebase or dashboard updates. Hashing `(release_notes + diff + config)` in the comment marker prevents redundant Bifrost calls.                                                                          |
| **Truncated or missing release notes** | Renovate occasionally truncates long changelogs or omits notes on multi-version jumps. In Phase 2, fall back to querying GitHub Releases between `oldVersion..newVersion` when the PR body only contains a link.                         |
| **Missed breaking changes**            | Relying solely on `"Breaking"` misses upstreams that use `Migration`, `Removed`, `⚠️`, or Conventional Commit `!:` syntax. Combine a keyword regex with major-version detection.                                                         |
| **Token bloat / noisy context**        | Restrict context to the changed app directory (`values.yaml`, `Chart.yaml`, templates/compose) and enforce a character cap before sending to Bifrost.                                                                                    |

---

## Phased Implementation Plan

### Phase 1: MVP in Gitea Actions

- [ ] Store `BIFROST_URL`, `BIFROST_API_KEY`, and `BIFROST_MODEL` in OpenBao and expose them to the CI runner job.
- [ ] Add `infrastructure/.gitea/scripts/renovate-breaking-check.py` to handle keyword/major-bump detection, input hashing, app config collection, Bifrost API invocation, and Gitea PR comment upsert.
- [ ] Add `infrastructure/.gitea/workflows/renovate-breaking-review.yaml` triggered on Renovate PRs (`opened`, `edited`, `synchronize`).
- [ ] Test against 2–3 real or synthetic Renovate PRs (one true breaking change, one non-applicable breaking change, one rebase edit).

### Phase 2: Signal Quality & Guardrails

- [ ] Add optional `breaking-change` label application when the AI verdict is `Applies` or `Needs Manual Check`.
- [ ] Configure Renovate automerge rules or branch protection to hold auto-merge when `breaking-change` is present.
- [ ] Add a GitHub Releases API fallback to fetch full release notes across intermediate versions when Renovate truncates the PR body.

### Phase 3: GitLab CI Portability

- [ ] Add a GitLab API adapter mode (`--forge gitlab`) to `renovate-breaking-check.py`.
- [ ] Wire the job into `.gitlab-ci.yml` during the [GitLab & Kargo Migration Plan](gitlab-kargo-migration.md) cutover.
