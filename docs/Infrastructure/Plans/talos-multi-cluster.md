---
title: Talos Multi-Cluster Architecture
description: Refactoring plan for converting talos-config from a single-cluster cl01tl layout into a multi-cluster fleet management repository
icon: material/server-network
---

<h1 align="center">Talos Multi-Cluster Architecture</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Architecture and zero-diff migration plan for refactoring <code>talos-config</code> to manage multiple Talos Linux Kubernetes clusters from a single repository.</figcaption>
</figure>

</br>

## Overview & Design Goals

- **Related Plan:** [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md) (PXE boot, ArgoCD hub-spoke bootstrap, and workload migration for `cl02tl`)
- **Related Plan:** [Talos Platform Roadmap & Medea OS](talos-medea-roadmap.md) (stay on Talos; Medea OS is the future path)

The `talos-config` repository currently manages a single cluster (`cl01tl`) with cluster metadata hardcoded in `mise.toml`, node inventory in a top-level `nodes.yaml`, and cluster-specific identity mixed into shared `patches/`.

Converting `talos-config` into a multi-cluster system requires:

1. **Per-cluster isolation**: Separate inventory, Talos/Kubernetes versions, secrets, and cluster-specific patches under `clusters/<cluster>/` so clusters can be upgraded and validated independently.
2. **Shared fleet defaults**: Keep hardware profiles (`common-nuc`, `common-rpi`, `worker-nuc`, `worker-rpi`) and fleet-wide infrastructure patches (Harbor registry mirrors, NTP, DNS, NUT, Tailscale, OIDC, CNI/kube-proxy/CoreDNS toggles) DRY under top-level `patches/`.
3. **Strict context pinning**: Wrap `talosctl` and `kubectl` with explicit `--context` flags derived from each cluster's manifest so tasks can never target the wrong cluster regardless of the shell's active context.
4. **Zero-diff migration for `cl01tl`**: Preserve byte-for-byte equivalent rendered machine configs for existing `cl01tl` nodes so the refactor introduces zero live changes.

```mermaid
flowchart TD
    Mise["mise.toml<br/>Shared Tool Pins & Tasks"] --> Lib[".mise/lib/talos.sh<br/>CLUSTER loader + context-pinned<br/>talosctl / kubectl wrappers"]
    Shared["patches/<br/>Fleet & Hardware Patches"] --> Gen["gen_config()"]
    Lib --> Gen

    subgraph CL01["clusters/cl01tl/"]
        C1["cluster.yaml<br/>versions, contexts, checks,<br/>profiles, nodes"]
        S1["secrets.yaml"]
        P1["patches/<br/>SANs, subnets, CIDRs, legacy CAs"]
    end

    subgraph CL02["clusters/cl02tl/"]
        C2["cluster.yaml<br/>versions, contexts, checks,<br/>profiles, nodes"]
        S2["secrets.yaml"]
        P2["patches/<br/>SANs, subnets, CIDRs"]
    end

    CL01 --> Gen
    CL02 --> Gen
    Gen --> Out["generated/&lt;cluster&gt;/&lt;profile&gt;.yaml<br/>(gitignored, ephemeral)"]
```

---

## 1. Target Directory Structure

Keep fleet-wide and hardware patches shared at the repository root, and isolate per-cluster state under `clusters/<name>/`:

```text
talos-config/
├── mise.toml                       # Shared CLI tool pins + task definitions (no single CLUSTER_NAME/ENDPOINT)
├── .mise/
│   ├── lib/talos.sh                # Cluster loader + context-pinned talosctl/kubectl wrappers
│   └── tasks/
│       ├── cluster/
│       ├── config/
│       ├── creds/                  # Context-aware talosconfig/kubeconfig tasks
│       └── node/
├── patches/                        # Shared fleet & hardware patches only
│   ├── common.yaml                 # Harbor mirrors, NTP, DNS, NUT, Tailscale, CNI/trim/hostname
│   ├── common-nuc.yaml
│   ├── common-rpi.yaml
│   ├── controlplane.yaml           # Shared CP settings (OIDC, kube-proxy/CoreDNS off, aggregator routing)
│   ├── controlplane-rpi.yaml
│   ├── worker.yaml                 # Shared worker sysctls + SecurityProfileConfig
│   ├── worker-nuc.yaml
│   └── worker-rpi.yaml
└── clusters/
    ├── cl01tl/
    │   ├── cluster.yaml            # Metadata, versions, contexts, workload checks, profiles, nodes
    │   ├── secrets.yaml            # Moved from default-config/secrets.yaml
    │   └── patches/                # Cluster-specific overrides (SANs, subnets, CIDRs, legacy CAs/tokens)
    │       ├── common.yaml
    │       ├── controlplane.yaml
    │       └── worker.yaml
    └── cl02tl/
        ├── cluster.yaml
        ├── secrets.yaml
        └── patches/
            └── common.yaml
```

> [!NOTE]
> Store ephemeral rendered configs under `generated/<cluster>/` (already covered by `generated/` in `.gitignore`) so operations across different clusters never collide.

---

## 2. Per-Cluster Manifest (`clusters/<name>/cluster.yaml`)

Replace the single-cluster `[env]` variables in `mise.toml` (`CLUSTER_NAME`, `CLUSTER_ENDPOINT`, `TALOS_VERSION`, `KUBERNETES_VERSION`) and the root `nodes.yaml` with a unified `clusters/<name>/cluster.yaml` per cluster:

```yaml
# clusters/cl01tl/cluster.yaml
cluster:
  name: cl01tl
  endpoint: https://cl01tl-api.alexlebens.dev:6443
  talos_version: v1.14.6
  kubernetes_version: v1.37.2
  talos_context: cl01tl
  kube_context: admin@cl01tl
  workload_checks: [ceph, cnpg, garage, openbao, pods]

profiles:
  rpi-controlplane:
    type: controlplane
    schematic: 070e27760c2adc547b8942693b3465d10f6b5b3333df5406fafd969ccc0c6d9f
    patches:
      - common
      - "@cluster/common"
      - common-rpi
      - controlplane
      - "@cluster/controlplane"
      - controlplane-rpi
  nuc-worker:
    type: worker
    schematic: f4349dcbef28747e322c54118ff80d982d4046ae1874c052918714d2dbbd2ae9
    patches:
      - common
      - "@cluster/common"
      - common-nuc
      - worker
      - "@cluster/worker"
      - worker-nuc

# Order matters for rolling operations: control planes first, then workers
nodes:
  talos-n9e-1ca: { ip: 10.232.1.11, profile: rpi-controlplane }
  talos-e85-fhl: { ip: 10.232.1.12, profile: rpi-controlplane }
  talos-9dl-v0b: { ip: 10.232.1.13, profile: rpi-controlplane }
  talos-cp0-5ig: { ip: 10.232.1.21, profile: nuc-worker }
  talos-v3c-hef: { ip: 10.232.1.22, profile: nuc-worker }
  talos-ix7-xku: { ip: 10.232.1.23, profile: nuc-worker }
```

- **Patch layering**: Prefixing cluster-local patches with `@cluster/` keeps shared patches DRY while preserving explicit patch order.
- **Tool pinning**: Keep `talosctl` and `kubectl` pinned in `mise.toml` at the newest version used across the fleet (both are backwards-compatible across adjacent minor releases), while each cluster's `talos_version` and `kubernetes_version` drive `gen_config` and upgrades.

---

## 3. Splitting Shared vs. Cluster-Specific Patches

Three existing files in `patches/` currently mix fleet-wide settings with `cl01tl` identity and networking:

| File                        | Move to `clusters/cl01tl/patches/`                                                                                                            | Keep in Shared `patches/`                                                                                                                                             |
| :-------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `patches/common.yaml`       | `machine.token`, `machine.certSANs`, `cluster.token`, `KubeNodeConfig` (`validSubnets`), `KubeClusterConfig`, `DiscoveryIdentityConfig`, `KubeNetworkConfig` (if CIDRs differ) | `KubeFlannelCNIConfig`, `HostnameConfig`, Harbor `RegistryMirrorConfig` & `RegistryTLSConfig`, `ResolverConfig`, `TimeSyncConfig`, `FilesystemTrimConfig`, NUT & Tailscale `ExtensionServiceConfig` |
| `patches/controlplane.yaml` | CA configs (`KubeAPIServerCAConfig`, `KubeAggregatorCAConfig`, etc.) and `KubeAPIServerConfig.certExtraSANs`                                   | `KubeAPIServerConfig.extraArgs`, `KubeAuthenticationConfig` (unless OIDC audience differs), `KubeProxyConfig`, `KubeCoreDNSConfig`                                    |
| `patches/worker.yaml`       | `machine.ca`                                                                                                                                  | `SysctlConfig`, `SecurityProfileConfig`                                                                                                                               |

> [!TIP]
> For **new** clusters, `talosctl gen config --with-secrets clusters/<name>/secrets.yaml` automatically generates tokens, CAs, `KubeClusterConfig`, and `DiscoveryIdentityConfig`. New clusters typically only need SANs, `validSubnets`, and any custom pod/service CIDRs in their cluster patches.

---

## 4. Context Isolation in `.mise/lib/talos.sh`

Currently, tasks invoke bare `talosctl` and `kubectl` commands against whichever default context is active in `~/.talos/config` and `~/.kube/config`. To prevent accidental cross-cluster mutations:

1. **Explicit cluster selection**: Require `CLUSTER=<name>` (for example, `CLUSTER=cl01tl mise run node:list`) instead of silently defaulting to production. Optionally allow a local override in a gitignored `mise.local.toml`.
2. **Resolve cluster paths & variables**:
    - `CLUSTER_DIR="${ROOT}/clusters/${CLUSTER}"`
    - `INVENTORY="${CLUSTER_DIR}/cluster.yaml"`
    - `GEN_DIR="${ROOT}/generated/${CLUSTER}"`
    - Load `CLUSTER_NAME`, `CLUSTER_ENDPOINT`, `TALOS_VERSION`, `KUBERNETES_VERSION`, `TALOS_CONTEXT`, and `KUBE_CONTEXT` from `$INVENTORY`.
3. **Context-pinned CLI wrappers**:
    ```bash
    talosctl() { command talosctl --context "$TALOS_CONTEXT" "$@"; }
    kubectl()  { command kubectl  --context "$KUBE_CONTEXT"  "$@"; }
    ```
4. **Patch & secret resolution in `gen_config`**:
    - Pass `--with-secrets "${CLUSTER_DIR}/secrets.yaml"`.
    - Resolve `@cluster/<p>` to `${CLUSTER_DIR}/patches/<p>.yaml` and `<p>` to `patches/<p>.yaml`.

---

## 5. Task Script Updates

| Task                                  | Current Single-Cluster Assumption                                            | Multi-Cluster Update                                                                                                                       |
| :------------------------------------ | :--------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| `creds:kubeconfig`                    | Hardcodes `-n 10.232.1.11` inline in `mise.toml`                             | Move to `.mise/tasks/creds/kubeconfig`, look up the first control plane IP via `role_ips controlplane`, and merge with the cluster context |
| `creds:talosconfig`                   | Points to `default-config/secrets.yaml` and writes `./talosconfig`           | Move to `.mise/tasks/creds/talosconfig`, read `${CLUSTER_DIR}/secrets.yaml`, and merge into `~/.talos/config` under `TALOS_CONTEXT`        |
| `cluster:workload-health`             | Unconditionally checks Ceph, CNPG, Garage, OpenBao, and pods                 | Iterate over `.cluster.workload_checks[]` from `cluster.yaml` so lighter clusters skip checks for operators they do not run                |
| `node:upgrade`                        | Always invokes `node:promote-primaries` on worker nodes                      | Gate `node:promote-primaries` on `cnpg` being present in `workload_checks`                                                                 |
| `config:validate` / `mise run check`  | Validates profiles from a single `nodes.yaml`                                | Validate the selected `CLUSTER` when set; when unset, loop over all `clusters/*/` directories so `mise run check` validates the full fleet |

---

## 6. Migration & Onboarding Sequence

### Phase 1 — Refactor `cl01tl` (Zero Diff)

1. Create `clusters/cl01tl/` and move `default-config/secrets.yaml` to `clusters/cl01tl/secrets.yaml`.
2. Split `cl01tl`-specific blocks out of `patches/{common,controlplane,worker}.yaml` into `clusters/cl01tl/patches/`.
3. Create `clusters/cl01tl/cluster.yaml` and remove the root `nodes.yaml` and single-cluster `[env]` vars in `mise.toml`.
4. Update `.mise/lib/talos.sh` and the tasks listed above.
5. Run `mise run check` to verify `shellcheck` and `talosctl validate`.
6. Run `CLUSTER=cl01tl mise run node:diff <node>` on one control plane and one worker and confirm **zero diff** before removing legacy `default-config/` and `refreshed-config-2026/`.
7. Update `talos-config/AGENTS.md`, `talos-config/.agents/rules/talos-core.md`, and the `talos` skill to reflect the `CLUSTER=<name>` workflow.

### Phase 2 — Onboard Additional Clusters (`cl02tl`, etc.)

1. Generate fresh cluster secrets:
    ```bash
    talosctl gen secrets -o clusters/cl02tl/secrets.yaml
    ```
2. Author `clusters/cl02tl/cluster.yaml` (versions, contexts, `workload_checks`, profiles, nodes) and `clusters/cl02tl/patches/common.yaml` (SANs, `validSubnets`, CIDRs).
3. Validate configs with `CLUSTER=cl02tl mise run config:validate`.
4. Generate and merge `talosconfig`, apply configs to nodes, bootstrap the cluster, and verify with `CLUSTER=cl02tl mise run cluster:health`.
