---
title: Multi-Cluster CI, GitOps & Cross-Repo Automation
description: Implementation plan for parameterizing Gitea CI workflows, manifest rendering, docs automation, and OpenTofu bucket discovery across cl01tl, cl02tl, and cl03tl
icon: material/source-branch
status: archived
completed: 2026-12-13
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

## Phase 1 — Multi-Cluster CI & GitOps Matrix (`infrastructure/`) — Completed

Implemented before adding the first `clusters/cl02tl/helm/` chart:

| Component                                                              | Previous `cl01tl` Assumption                                                                                         | Multi-Cluster Implementation                                                                                                                                                                                                                                 |
| :--------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.mise/tasks/gitea/detect-helm`                                        | Filters `^clusters/${CLUSTER}/helm/` for a single cluster                                                            | Added `--all-clusters` flag parsing `^clusters/([^/]+)/helm/([^/]+)/`, keying pass-state by `<cluster>/<chart>`, and emitting `{cluster, chart}` JSON objects                                                                                                |
| `.gitea/workflows/test-chart.yaml`                                     | Triggers on `clusters/cl01tl/helm/**`, `env.CLUSTER: "cl01tl"`, and `hashFiles('clusters/cl01tl/api-versions.yaml')` | Triggers on `clusters/*/helm/**`, consumes `{cluster, chart}` matrix objects, keys `crd-schemas` by `${{ matrix.target.cluster }}` and `chart-pass-state-v2`, and loads per-cluster `KUBECONFIG_<CLUSTER>` secrets (with `KUBECONFIG` fallback for `cl01tl`) |
| `.mise/tasks/gitea/detect-manifests`                                   | Filters `^clusters/${CLUSTER}/helm/`                                                                                 | Added `--list-clusters` mode emitting `clusters-matrix` after Kargo bootstrap/delete filtering                                                                                                                                                               |
| `.gitea/workflows/render-manifests.yaml`                               | Hardcodes `CLUSTER: "cl01tl"` and `cl01tl` Helm/CRD cache keys                                                       | Fans out sequentially (`max-parallel: 1`) over changed clusters with optional `workflow_dispatch` `cluster` input, isolates Helm/CRD caches per cluster, and writes to `clusters/<cluster>/manifests/`                                                       |
| `.gitea/workflows/sync-kargo-api-versions.yaml` & `.mise/tasks/kube/*` | Triggers on `clusters/cl01tl/helm/**` with `CLUSTER: "cl01tl"` and bare `kubectl`                                    | Triggers on `clusters/*/helm/**`, fans out across clusters with `api-versions.yaml`, uses `k8s_kubectl` in `kube:generate-schemas` / `kube:sync-kargo-api-versions` (and `--cluster` in `kube:kargo-pending`), and formats `chore(<cluster>): ...` PRs       |
| `.gitea/workflows/rebalance-backup-schedules.yaml`                     | `CLUSTER: "cl01tl"`                                                                                                  | Iterates across all `clusters/*/helm` directories (with optional `workflow_dispatch` `cluster` input)                                                                                                                                                        |
| `clusters/cl02tl/api-versions.yaml`                                    | Empty 0-byte placeholder                                                                                             | Populated with baseline `v1.37.4` core Kubernetes `apiVersions` for offline Helm rendering until `cl02tl` is online                                                                                                                                          |

> [!NOTE]
> CI workflows resolve per-cluster kubeconfigs from `KUBECONFIG_<CLUSTER>` secrets (`KUBECONFIG_CL01TL` falling back to `KUBECONFIG`, plus `KUBECONFIG_CL02TL` and `KUBECONFIG_CL03TL`). When a spoke cluster secret is unset, live CRD schema generation and `sync-kargo-api-versions` skip cleanly while offline chart rendering and `kubeconform` validation continue using the committed `clusters/<cluster>/api-versions.yaml`.

---

## Phase 2 — Cross-Repo Docs, OpenTofu & Renovate — Completed

Implemented ahead of migrating or deploying the first workload to `cl02tl` or `cl03tl`:

1. **`docs/` Resource Extraction & App Parity (Completed):**
    - Updated `docs/.mise/lib/extract_resources.py` (`discover_cluster_manifests`, `extract_app_resources`) to scan `MANIFESTS_DIR / "clusters" / "*" / "manifests"` and tag extracted resources with their `cluster`.
    - Updated `docs/.mise/tasks/sync/docs`, `docs/.mise/tasks/check/docs`, and `docs/mise.toml` (removing the hardcoded `cl01tl` `CLUSTER` default) to iterate across all `infrastructure/clusters/*/helm/` directories (or filter via `--cluster <cluster>`) and map pages under `docs/Applications/<cluster>/<app>.md`.
2. **`infrastructure/tofu/buckets/` S3 Discovery (Completed):**
    - Updated `tofu/buckets/locals.tf` (`clusters_dir`) to scan `fileset(local.clusters_dir, "*/helm/*/values.yaml")` across all clusters instead of only `clusters/cl01tl/helm`.
    - Broadened path triggers in `.gitea/workflows/tofu-buckets-plan.yaml` and `.gitea/workflows/tofu-buckets-apply.yaml` to match `clusters/*/helm/<app>/**` for S3-consuming charts across clusters.
3. **`infrastructure/renovate.json` (Completed):**
    - Generalized `matchFileNames` for `clusters/cl01tl/helm/cloudnative-pg/values.yaml` to `clusters/*/helm/cloudnative-pg/values.yaml`.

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
