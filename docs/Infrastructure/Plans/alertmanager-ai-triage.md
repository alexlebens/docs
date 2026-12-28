---
title: Alertmanager AI Triage Workflow
description: Architecture and implementation plan for automated read-only Alertmanager alert investigation using HolmesGPT (recommended) or n8n with Bifrost and Gitea issue deduplication
icon: simple/prometheus
---

<h1 align="center">Alertmanager AI Triage Workflow</h1>

<figure markdown="span">
  ![Prometheus](/images/logos/prometheus.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Automated Alertmanager triage pipeline using HolmesGPT and Bifrost to perform read-only cluster investigations and open deduplicated Gitea issues.</figcaption>
</figure>

</br>

## Overview & Goal

- **Tracking:** [INF-117](https://kaneo.alexlebens.dev/homelab/task/INF-117/trigger-ai-workflow-on-alertmanager-alert) (Kaneo)

When alerts fire in [kube-prometheus-stack](../../Applications/cl01tl/kube-prometheus-stack.md), initial triage typically involves repeating the same read-only steps: checking Kubernetes events, inspecting pod status/restart reasons, tailing container logs in [Loki](../../Applications/cl01tl/loki.md), and checking related metrics.

This plan defines a read-only AI investigation pipeline that receives Alertmanager webhooks, gathers live cluster and observability evidence via **HolmesGPT** (recommended) backed by **Bifrost**, and opens or updates a deduplicated triage issue in [Gitea](../../Applications/cl01tl/gitea.md) (which can sync to [Kaneo](../../Applications/cl01tl/kaneo.md)).

```mermaid
flowchart LR
    AM["Alertmanager<br/>(warning / critical,<br/>filtered & grouped)"] -->|"Webhook"| Gate{"Cooldown &<br/>Storm Gate"}
    Gate -->|"In Cooldown"| Append["Append Recurrence<br/>Comment to Gitea Issue"]
    Gate -->|"Alert Storm"| Storm["Open Single Grouped<br/>Alert-Storm Issue"]
    Gate -->|"Investigate"| Holmes["HolmesGPT<br/>(Read-Only RBAC)"]
    Holmes -->|"Read-Only Tools"| Obs["K8s API (Events / Pods / Logs)<br/>+ Prometheus + Loki"]
    Holmes -->|"OpenAI-Compatible API"| Bifrost["Bifrost AI Gateway"]
    Bifrost -->|"Root-Cause Report"| Upsert["Gitea Issue Upsert<br/>(<!-- alert-key:<hash> -->)"]
    Upsert -->|"Sync"| Kaneo["Kaneo Board"]
```

---

## Architecture Options Evaluated

| Criterion                 | Option 1: HolmesGPT + Bifrost _(Recommended)_                                                                                                | Option 2: `n8n` Webhook + Deterministic Collector _(Alternative)_                                                             |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------- |
| **Investigation Depth**   | **Multi-step agentic tool use.** Dynamically follows clues across K8s events, pod logs, Prometheus metrics, and Loki queries.                | **Single-shot static bundle.** Fetches a fixed set of K8s events/logs for the alert's labels and sends one prompt to Bifrost. |
| **Kubernetes Native**     | Purpose-built for Alertmanager + Kubernetes with maintained read-only toolsets (`kubernetes/core`, `kubernetes/logs`, `prometheus`, `loki`). | Requires custom scripting or sidecar glue in `n8n` to query Kubernetes API, Prometheus, and Loki.                             |
| **Operational Footprint** | Adds one lightweight Helm deployment on `cl01tl`.                                                                                            | Reuses existing `n8n` deployment; no new workload required.                                                                   |
| **Token Cost Control**    | Moderate — agentic tool loops need an explicit max-steps / token budget cap.                                                                 | Very predictable — always 1 LLM call per non-deduplicated alert.                                                              |
| **Best Fit**              | Primary path for real root-cause triage across ~130 diverse Helm workloads.                                                                  | Good fallback or thin wrapper around HolmesGPT for webhook routing, storm gating, and Gitea issue upserts.                    |

> [!TIP]
> **Hybrid Sweet Spot:** Use **HolmesGPT** as the investigation engine and either a small Python bridge or **`n8n`** as the thin webhook front-end that enforces cooldowns, storm circuit-breaking, and Gitea issue deduplication before invoking HolmesGPT's HTTP API (`/api/investigate`).

---

## Recommended Path: HolmesGPT on `cl01tl`

### 1. Deployment & Bifrost Integration

- Deploy **HolmesGPT** (`robusta/holmes`) on `cl01tl` via a Helm chart following standard homelab conventions.
- Point HolmesGPT's OpenAI-compatible provider settings at **Bifrost** (`OPENAI_API_BASE` / `API_KEY` / model name) sourced from [OpenBao](../../Applications/cl01tl/openbao.md) via `ExternalSecret`.
- Cap agentic tool iterations (e.g., `max_steps: 8–10`) and request timeouts so a single alert cannot stall or burn excess tokens.

### 2. Enabled Read-Only Toolsets

Configure HolmesGPT with strictly read-only integrations into existing `cl01tl` observability services:

- **`kubernetes/core` & `kubernetes/logs`**: Inspect pod phases, `lastState.terminated` (`OOMKilled`, exit codes), recent namespace/object `Events`, workload specs, PVCs, and current/`--previous` container logs.
- **`prometheus/metrics`**: Query the internal Prometheus service in [kube-prometheus-stack](../../Applications/cl01tl/kube-prometheus-stack.md) for recent CPU, memory, disk, and error-rate series tied to the alert labels.
- **`loki`**: Query internal [Loki](../../Applications/cl01tl/loki.md) endpoints for error/warn log lines around `startsAt` when container logs have already rotated.
- **Custom Runbook Context (Phase 3)**: Optionally mount or expose selected runbook snippets from `docs/` so HolmesGPT aligns recommendations with homelab GitOps conventions (e.g., never suggesting `kubectl edit` on ArgoCD-managed resources).

### 3. Output Delivery to Gitea

Because HolmesGPT's primary job is investigation, pair it with a lightweight Gitea issue upserter (either a small Python webhook service or an `n8n` workflow calling HolmesGPT's `/api/investigate` endpoint):

1. Receives the Alertmanager webhook payload.
2. Computes the normalized deduplication key and checks Gitea for an existing open issue.
3. Calls HolmesGPT only when a new investigation is warranted (not in cooldown and not suppressed by the storm circuit breaker).
4. Formats and posts the HolmesGPT findings to Gitea with the `ai-triage` label and hidden deduplication marker.

---

## Alternative Path: `n8n` Webhook + Deterministic Collector

If keeping workload count minimal is prioritized over multi-step agentic investigation, the entire pipeline can run inside `n8n`:

1. **Webhook Trigger**: Alertmanager posts directly to an `n8n` webhook endpoint.
2. **Gate & Deduplicate**: `n8n` checks a cooldown store (or Gitea open issues) using the normalized alert key.
3. **Deterministic Evidence Bundle**: Based on alert labels (`namespace`, `pod`, `deployment`, `node`, `persistentvolumeclaim`), collect:
    - Alert annotations, labels, and `startsAt` timestamp.
    - Last 30 minutes of Kubernetes `Events` for the target object/namespace.
    - Pod container status (`reason`, `exitCode`, `restartCount`).
    - Tail of the last 50–100 log lines (or a scoped Loki error query).
4. **Bifrost Call**: Single `POST /v1/chat/completions` request asking for structured root-cause analysis.
5. **Gitea Upsert**: Create or update the Gitea issue via the Gitea REST API.

---

## Design Mitigations

### 1. Spam & Alert Storm Control

- **Alertmanager Filtering**: Add a dedicated `ai-triage` receiver with `continue: true` matching only actionable alerts (`severity=~"warning|critical"`). Explicitly exclude `Watchdog`, `InfoInhibitor`, and known noisy/informational rules.
- **Alertmanager Grouping**:
    - `group_by: ['alertname', 'namespace', 'workload']`
    - `group_wait: 2m` (lets transient blips clear before triggering)
    - `group_interval: 15m`
    - `repeat_interval: 12h`
    - `send_resolved: true`
- **Cooldown Gate**: Enforce a per-alert-key cooldown (6–12 hours) so flapping alerts do not trigger repeated LLM investigations.
- **Storm Circuit Breaker**: If more than **5 distinct alerts fire within 2 minutes** (e.g., node reboot or network blip), suppress individual investigations and open a single grouped **"Alert Storm Detected"** Gitea issue listing the firing alerts.

### 2. Duplicate Gitea Issues & Lifecycle

- **Normalized Dedup Key**: Alertmanager's native `fingerprint` changes whenever a Kubernetes pod restarts with a new generated suffix. Normalize the key to:
    - `sha256(alertname | namespace | workload_or_owner | node)` (falling back to `fingerprint` when workload labels are absent).
- **Hidden Marker + Upsert**: Embed `<!-- alert-key:<hash> -->` in the Gitea issue body and apply an `ai-triage` label.
    - **Open issue exists + `firing`**: Append a concise recurrence comment (skip Bifrost unless cooldown expired).
    - **Open issue exists + `resolved`**: Append a resolution timestamp comment; leave open for human review (or optionally auto-close if no human commented).
    - **No open issue + `firing`**: Run HolmesGPT/Bifrost and open a new Gitea issue.
- **GitLab Portability**: Keep the issue upsert helper behind a thin forge interface so it can target GitLab Issues during the [GitLab & Kargo Migration Plan](gitlab-kargo-migration.md).

### 3. Read-Only Access & Security

- **Least-Privilege K8s RBAC**: Run HolmesGPT (or the collector) under a dedicated `ServiceAccount` bound to a custom read-only `ClusterRole`:
    - **Allowed (`get`, `list`)**: `pods`, `pods/log`, `events`, `deployments`, `statefulsets`, `daemonsets`, `replicasets`, `jobs`, `cronjobs`, `persistentvolumeclaims`, `nodes`, `ingresses`, `httproutes`.
    - **Explicitly Excluded**: `secrets` (never readable by the triage service) and unrestricted `configmaps` dumps, preventing accidental credential leakage into Bifrost prompts.
- **Scoped Forge Token**: Issue a Gitea token limited strictly to **issues read/write** (no repository code write or admin scopes).
- **Prompt Injection Defense**: Container logs and Kubernetes event messages are untrusted input. Wrap all collected telemetry in explicit data delimiters and ensure the triage service has zero mutating cluster or Git permissions.

### 4. Accuracy & Evidence Grounding

- **Structured Output Contract**: Require HolmesGPT/Bifrost to format every Gitea issue with:
    1. **Confidence Rating**: `High` / `Medium` / `Low — Manual Triage Needed`
    2. **Observed Evidence**: Exact cited Kubernetes events, exit codes, or log lines (no unverified claims)
    3. **Likely Root Cause(s)**: Top 1–2 ranked hypotheses
    4. **Read-Only Next Checks**: Exact `kubectl` / PromQL / LogQL commands for human verification
    5. **GitOps Reminder**: Note that configuration fixes must be applied declaratively in `infrastructure/` rather than via live `kubectl` mutations
- **Fail-Safe Behavior**: If evidence is insufficient (e.g., pod already garbage-collected and no Loki logs found), explicitly report `Low` confidence instead of speculating.

---

## Phased Implementation Plan

### Phase 1: HolmesGPT MVP (Read-Only CLI / Dry-Run)

- [ ] Provision Bifrost API credentials for triage in [OpenBao](../../Applications/cl01tl/openbao.md) and define a scoped Gitea issues-only token.
- [ ] Create the HolmesGPT Helm chart under `infrastructure/clusters/cl01tl/helm/holmesgpt/` with a custom read-only `ClusterRole` (explicitly excluding `secrets`).
- [ ] Enable `kubernetes/core`, `kubernetes/logs`, `prometheus/metrics`, and `loki` toolsets and validate against 2–3 synthetic/historical alerts (e.g., `CrashLoopBackOff`, `OOMKilled`, `PVCFillingUp`).

### Phase 2: Alertmanager Webhook, Dedup & Storm Gate

- [ ] Build the thin Alertmanager webhook bridge (Python microservice or `n8n` workflow) implementing normalized `alert-key` hashing, per-key cooldown, global storm circuit breaker, and Gitea issue upsert.
- [ ] Add the filtered `ai-triage` receiver (`severity=~"warning|critical"`, excluding `Watchdog` / `InfoInhibitor`) to [kube-prometheus-stack](../../Applications/cl01tl/kube-prometheus-stack.md) Alertmanager config.
- [ ] Verify end-to-end behavior on firing, repeated firing (deduped), resolved, and simulated alert-storm payloads.

### Phase 3: Signal Tuning & GitLab Readiness

- [ ] Tune Alertmanager exclusions, cooldown windows, and HolmesGPT `max_steps` based on 2–4 weeks of real homelab alerts.
- [ ] Add homelab GitOps prompt guidelines / runbook references so remediation notes align with ArgoCD and Helm conventions.
- [ ] Add a GitLab Issues adapter to the upsert bridge ahead of the [GitLab & Kargo Migration Plan](gitlab-kargo-migration.md).
