---
title: Multi-Cluster CI, GitOps & Cross-Repo Automation
description: Implementation plan for parameterizing Gitea CI workflows, manifest rendering, docs automation, and OpenTofu bucket discovery across cl01tl, cl02tl, and cl03tl
icon: material/source-branch
---

<h1 align="center">Multi-Cluster CI, GitOps &amp; Cross-Repo Automation</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Roadmap for removing remaining <code>cl01tl</code> assumptions across Gitea Actions workflows, manifest rendering, documentation sync, and OpenTofu bucket discovery so <code>cl02tl</code> and <code>cl03tl</code> workloads operate as first-class citizens.</figcaption>
</figure>

</br>

## Overview

- **Tracking:** [INF-125](https://kaneo.alexlebens.dev/homelab/task/INF-125/multi-cluster-ci-gitops-cross-repo-automation) (Kaneo)
- **Prerequisite:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md)
- **Related Plan:** [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md)

The baseline multi-cluster quick wins in `infrastructure/` are already in place:
- `.mise/tasks/gitea/argocd-diff` derives `stack-${CLUSTER}` instead of hardcoding `stack-cl01tl`.
- `.gitea/workflows/prettier.yaml` ignores `clusters/*/helm/**`.
- `.mise/lib/k8s.sh` (`k8s_resolve_context` and `k8s_kubectl`) and `.mise/tasks/check/kubectl` resolve `--context` from `KUBE_CONTEXT` or `clusters/<cluster>/talos/cluster.yaml` when present in local kubeconfig.

This plan covers the remaining two phases required before onboarding Helm charts and rendered manifests under `clusters/cl02tl/` and `clusters/cl03tl/`.

```mermaid
flowchart TD
    PR["Pull Request / Merge<br/>clusters/&lt;cluster&gt;/helm/**"] --> Detect["detect-helm / detect-manifests<br/>emit {cluster, chart} pairs"]
    Detect --> Matrix["Per-Cluster CI Jobs<br/>isolated Helm, CRD &amp; pass-state caches"]
    Matrix --> Manifests["infrastructure-manifests<br/>clusters/&lt;cluster&gt;/manifests/"]
    Manifests --> Docs["docs/ Automation<br/>extract_resources.py, sync:docs, check:docs"]
    PR --> Tofu["tofu/buckets/<br/>scan clusters/*/helm/*/values.yaml"]
```

---

## Phase 1 — Multi-Cluster CI & GitOps Matrix (`infrastructure/`)

Implement before adding the first `clusters/cl02tl/helm/` chart:

| Component | Current `cl01tl` Assumption | Multi-Cluster Target |
| :--- | :--- | :--- |
| `.mise/tasks/gitea/detect-helm` | Filters `^clusters/${CLUSTER}/helm/` for a single cluster | Add `--all-clusters` (or parse `^clusters/([^/]+)/helm/([^/]+)/`) and emit `{cluster, chart}` JSON objects |
| `.gitea/workflows/test-chart.yaml` | Triggers on `clusters/cl01tl/helm/**`, `env.CLUSTER: "cl01tl"`, and `hashFiles('clusters/cl01tl/api-versions.yaml')` | Trigger on `clusters/*/helm/**`; consume `{cluster, chart}` matrix objects; key `crd-schemas` and `chart-pass-state` caches by `${{ matrix.cluster }}`; pass spoke kube context/API versions |
| `.mise/tasks/gitea/detect-manifests` | Filters `^clusters/${CLUSTER}/helm/` | Support multi-cluster detection or per-cluster invocation |
| `.gitea/workflows/render-manifests.yaml` | Hardcodes `CLUSTER: "cl01tl"` and `cl01tl` Helm/CRD cache keys | Fan out over changed clusters (with optional `workflow_dispatch` `cluster` input), isolate caches per cluster, and write to `clusters/<cluster>/manifests/` |
| `.gitea/workflows/sync-kargo-api-versions.yaml` & `.mise/tasks/kube/kargo-pending` | Triggers on `clusters/cl01tl/helm/**` with `CLUSTER: "cl01tl"` and `chore(cl01tl): ...` PR titles | Trigger on `clusters/*/helm/**`, loop over clusters containing `api-versions.yaml`, and format `chore(<cluster>): ...` commit/PR titles |
| `.gitea/workflows/rebalance-backup-schedules.yaml` | `CLUSTER: "cl01tl"` | Keep `cl01tl`-only while stateful backups stay exclusively on `cl01tl`, or iterate across `clusters/*/helm` if another cluster runs VolSync/CNPG |

> [!NOTE]
> Once `cl02tl` or `cl03tl` runs workloads that need `check:kubectl` server-side dry-runs in CI, ensure the Gitea runner has read-only kubeconfig contexts (or per-cluster `api-versions.yaml` snapshots) for spoke clusters.

---

## Phase 2 — Cross-Repo Docs, OpenTofu & Renovate

Implement when migrating or deploying the first workload to `cl02tl` or `cl03tl`:

1. **`docs/` Resource Extraction & App Parity**:
   - Update `docs/.mise/lib/extract_resources.py` (`CLUSTERS_MANIFESTS`) to scan `MANIFESTS_DIR / "clusters" / "*" / "manifests"` and tag extracted resources with their cluster.
   - Update `docs/.mise/tasks/sync/docs` and `docs/.mise/tasks/check/docs` (currently defaulting `CLUSTER = os.environ.get("CLUSTER", "cl01tl")`) to iterate across all `infrastructure/clusters/*/helm/` directories and map pages under `docs/Applications/<cluster>/<app>.md`.
2. **`infrastructure/tofu/buckets/` S3 Discovery**:
   - Update `tofu/buckets/locals.tf` (`helm_dir`) to scan `fileset(..., "../../clusters/*/helm/*/values.yaml")` instead of only `clusters/cl01tl/helm` if `cl02tl`/`cl03tl` charts declare `s3-bucket:` blocks.
   - Broaden path triggers in `.gitea/workflows/tofu-buckets-plan.yaml` and `.gitea/workflows/tofu-buckets-apply.yaml` to match multi-cluster chart paths.
3. **`infrastructure/renovate.json`**:
   - Generalize `matchFileNames` for `clusters/cl01tl/helm/cloudnative-pg/values.yaml` to `clusters/*/helm/cloudnative-pg/values.yaml` if CNPG is ever deployed outside `cl01tl`.

---

## Intentionally `cl01tl`-Scoped Components

Leave the following tied to `cl01tl` unless the underlying physical service moves:

- **Garage Tier B (`b_cl01tl`)**: `tofu/buckets/{main,locals,outputs,providers,secrets}.tf`, `.mise/tasks/app/tofu-adopt-garage-bucket`, and `docs/.mise/tasks/sync/schedules` (`b_cl01tl` tier).
- **Hub Platform Services**: `tofu/harbor/providers.tf` (`cl01tl/harbor/tofu`), `.gitea/workflows/update-komodo-periphery.yaml` / `.mise/tasks/gitea/detect-periphery`, and `tofu/unifi/` network definitions.

---

## Verification

Run the validation suites after each phase:

```bash
# In infrastructure/
mise run check:bash
mise run check:workflows
mise run test:bash

# In docs/
mise run check:docs
mise run build
mise run check:links
mise run test
```
