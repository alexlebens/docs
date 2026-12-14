---
title: Talos Multi-Cluster Architecture
description: Plan for consolidating Talos fleet management into the public infrastructure monorepo (talos/ + clusters/<cluster>/talos/) with SOPS encryption for cl01tl, cl02tl, and cl03tl
icon: material/server-network
status: archived
completed: 2026-12-13
---

<h1 align="center">Talos Multi-Cluster Architecture</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Architecture and zero-diff migration plan for consolidating <code>talos-config</code> into the public <code>infrastructure</code> monorepo with SOPS + <code>age</code> encryption across <code>cl01tl</code>, <code>cl02tl</code>, and <code>cl03tl</code>.</figcaption>
</figure>

</br>

## Overview & Design Goals

- **Related Plan:** [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md) (PXE boot, ArgoCD hub-spoke bootstrap, and workload migration for `cl02tl`)
- **Related Plan:** [Multi-Cluster CI, GitOps & Cross-Repo Automation](multi-cluster-ci-gitops.md) (parameterizing Gitea CI, manifest rendering, docs sync, and OpenTofu across clusters)
- **Related Plan:** [Talos Platform Roadmap & Medea OS](talos-medea-roadmap.md) (stay on Talos; Medea OS is the future path)

The legacy `talos-config` repository is private because it tracks unencrypted Talos cluster secrets (`secrets.yaml`, inline tokens, and CAs) in Git history and manages only a single cluster (`cl01tl`).

Consolidating Talos fleet management into the public `infrastructure` monorepo requires:

1. **Clean public history**: Copy only sanitized, secret-free patches and SOPS-encrypted secrets into `infrastructure/` with zero legacy secret history, then archive/retire the private `talos-config` repository.
2. **Per-cluster isolation (`clusters/<cluster>/talos/`)**: Separate inventory, Talos/Kubernetes versions, SOPS-encrypted secrets, and cluster-specific patches under `clusters/{cl01tl,cl02tl,cl03tl}/talos/` alongside each cluster's `helm/` and `manifests/`.
3. **Shared fleet defaults (`talos/`)**: Keep hardware profiles (`common-nuc`, `common-rpi`, `worker-nuc`, `worker-rpi`), Image Factory schematics, and fleet-wide infrastructure patches (Harbor registry mirrors, NTP, DNS, NUT, Tailscale, OIDC, CNI/kube-proxy/CoreDNS toggles) DRY under top-level `talos/`.
4. **Strict context pinning**: Require explicit `TALOS_CLUSTER=<name>` (or `--cluster <name>`) and wrap `talosctl` and `kubectl` with explicit `--context` flags derived from each cluster's manifest so tasks can never target `cl01tl` by accident.
5. **Zero-diff migration for `cl01tl`**: Preserve byte-for-byte equivalent rendered machine configs for existing `cl01tl` nodes so the refactor introduces zero live changes.

```mermaid
flowchart TD
    Mise["infrastructure/mise.toml<br/>Shared Tool Pins & Tasks"] --> Lib[".mise/lib/talos.sh<br/>TALOS_CLUSTER loader, SOPS/dummy secrets,<br/>context-pinned wrappers"]
    Shared["talos/<br/>patches/ &amp; schematics/"] --> Gen["talos_gen_config()"]
    Lib --> Gen

    subgraph CL01["clusters/cl01tl/talos/"]
        C1["cluster.yaml"]
        S1["secrets.sops.yaml"]
        P1["patches/"]
    end

    subgraph CL02["clusters/cl02tl/talos/"]
        C2["cluster.yaml"]
        S2["secrets.sops.yaml"]
        P2["patches/"]
    end

    subgraph CL03["clusters/cl03tl/talos/"]
        C3["cluster.yaml"]
        S3["secrets.sops.yaml"]
        P3["patches/"]
    end

    CL01 --> Gen
    CL02 --> Gen
    CL03 --> Gen
    Gen --> Out["clusters/&lt;cluster&gt;/talos/generated/&lt;profile&gt;.yaml<br/>(gitignored, ephemeral)"]
```

---

## 1. Target Directory Structure

Keep fleet-wide patches and Image Factory schematics shared under `talos/` at the `infrastructure/` root, and isolate per-cluster state under `clusters/<name>/talos/`:

```text
infrastructure/
├── .sops.yaml                          # SOPS age encryption rules for **/*.sops.yaml
├── mise.toml                           # Shared CLI tool pins (talosctl, sops, age) + tasks
├── .gitea/workflows/test-talos.yaml    # PR validation (dummy secrets) + Trivy secret scan
├── .mise/
│   ├── lib/talos.sh                    # Cluster loader, SOPS/dummy secrets, context-pinned wrappers
│   └── tasks/
│       ├── check/talos                 # talosctl validate (dummy secrets) + Trivy secret scan
│       └── talos/                      # cluster, config, creds, and node lifecycle tasks
├── talos/                              # Shared fleet & capability assets (secret-free)
│   ├── schematics/                     # Declarative Image Factory YAML per profile
│   └── patches/
│       ├── common.yaml                 # Harbor mirrors, NTP, DNS, CNI/trim/hostname, sysctls, image GC
│       ├── controlplane.yaml           # Shared CP settings (etcd, OIDC, kube-proxy/CoreDNS off, aggregator routing)
│       ├── local-storage-node.yaml     # EPHEMERAL + XFS local-storage volume & node labels
│       ├── rook-mon-node.yaml          # Rook-Ceph monitor node labels
│       └── rook-osd-node.yaml          # Rook-Ceph OSD labels, csi-disk raw volume, rbd/nbd modules
└── clusters/
    ├── cl01tl/
    │   ├── helm/
    │   ├── manifests/
    │   └── talos/
    │       ├── cluster.yaml            # Metadata, versions, contexts, workload checks, profiles, nodes
    │       ├── secrets.sops.yaml       # SOPS-encrypted Talos secrets bundle
    │       └── patches/                # Cluster overrides (SANs, subnets, CIDRs, legacy CAs/tokens)
    ├── cl02tl/
    │   └── talos/
    │       ├── cluster.yaml
    │       ├── secrets.sops.yaml
    │       └── patches/
    └── cl03tl/
        └── talos/
            ├── cluster.yaml
            ├── secrets.sops.yaml
            └── patches/
```

> [!NOTE]
> Store ephemeral rendered configs under `clusters/<cluster>/talos/generated/` (covered by `.gitignore`) so operations across different clusters never collide. Existing Helm/ArgoCD CI workflows (`detect-helm`, `detect-manifests`) scope strictly to `clusters/<cluster>/helm/`, so `clusters/<cluster>/talos/` does not trigger chart builds.

---

## 2. Per-Cluster Manifest (`clusters/<name>/talos/cluster.yaml`)

Each cluster defines its metadata, pinned versions (with Renovate annotations), contexts, workload health checks, profiles, and node inventory in `clusters/<name>/talos/cluster.yaml`:

```yaml
# clusters/cl01tl/talos/cluster.yaml
cluster:
    name: cl01tl
    endpoint: https://cl01tl-api.alexlebens.dev:6443
    # renovate: datasource=github-releases depName=siderolabs/talos
    talos_version: v1.14.6
    # renovate: datasource=github-releases depName=kubernetes/kubernetes
    kubernetes_version: v1.37.2
    talos_context: cl01tl
    kube_context: admin@cl01tl
    workload_checks: [ceph, cnpg, garage, openbao, pods]

profiles:
    nuc-controlplane:
        type: controlplane
        schematic: f4349dcbef28747e322c54118ff80d982d4046ae1874c052918714d2dbbd2ae9
        patches:
            - common
            - '@cluster/common'
            - controlplane
            - '@cluster/controlplane'
            - rook-mon-node
            - rook-osd-node
            - local-storage-node
    nuc-worker:
        type: worker
        schematic: f4349dcbef28747e322c54118ff80d982d4046ae1874c052918714d2dbbd2ae9
        patches:
            - common
            - '@cluster/common'
            - rook-osd-node
            - local-storage-node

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
- **Declarative schematics**: Store Image Factory definitions as YAML under `talos/schematics/<profile>.yaml` so schematic IDs in `cluster.yaml` are reproducible.
- **Tool pinning**: Keep `talosctl`, `sops`, `age`, and `kubectl` pinned in `infrastructure/mise.toml` at the newest version used across the fleet, while each cluster's `talos_version` and `kubernetes_version` drive `talos_gen_config` and upgrades.

---

## 3. Secrets & Public-Repo Hygiene (SOPS + `age`)

OpenBao runs inside `cl01tl`, so storing Talos bootstrap secrets in OpenBao creates a circular dependency during a full `cl01tl` recovery. Encrypting secrets in Git with **SOPS + `age`** keeps the monorepo self-contained and safe to publish:

1. **Host-only `age` key**: Generate `~/.config/sops/age/keys.txt` on the host (`age-keygen`) and back it up offline. Never commit it or mount it into the dev container.
2. **Encrypted bundles & secret patches**:
    - Store each cluster's Talos secrets in `clusters/<name>/talos/secrets.sops.yaml`.
    - Any non-Talos secrets embedded in patches (e.g., Tailscale auth keys, NUT passwords, registry credentials) go into `*.sops.yaml` patches rather than plaintext YAML.
    - `.sops.yaml` scopes encryption rules to `^(clusters/[^/]+/talos|talos)/.*\.sops\.ya?ml$`.
3. **Dummy-secret validation in CI & dev container**:
    - `mise run check:talos` (and `.gitea/workflows/test-talos.yaml`) defaults to ephemeral `talosctl gen secrets` dummy bundles and skips `*.sops.yaml` patches, allowing `talosctl validate --mode metal --strict` to run in CI and inside the dev container without the `age` private key.
4. **Formatting & leak guardrails**:
    - `.prettierignore` excludes `**/*.sops.yaml` and `**/*.sops.yml` so Prettier never invalidates SOPS MACs.
    - `.gitignore` blocks plaintext `secrets.yaml`, `generated/`, `talosconfig`, and `kubeconfig`.
    - `mise run check:talos --step trivy` runs `trivy fs --scanners secret` on `talos/` and `clusters/*/talos/`.

### Splitting Shared vs. Cluster-Specific Patches

Three existing files in `talos-config/patches/` currently mix fleet-wide settings with `cl01tl` identity and networking:

| File                        | Move to `clusters/cl01tl/talos/patches/`                                                                                                                                       | Keep in Shared `talos/patches/`                                                                                                                                                                     |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `patches/common.yaml`       | `machine.token`, `machine.certSANs`, `cluster.token`, `KubeNodeConfig` (`validSubnets`), `KubeClusterConfig`, `DiscoveryIdentityConfig`, `KubeNetworkConfig` (if CIDRs differ) | `KubeFlannelCNIConfig`, `HostnameConfig`, Harbor `RegistryMirrorConfig` & `RegistryTLSConfig`, `ResolverConfig`, `TimeSyncConfig`, `FilesystemTrimConfig`, NUT & Tailscale `ExtensionServiceConfig` |
| `patches/controlplane.yaml` | CA configs (`KubeAPIServerCAConfig`, `KubeAggregatorCAConfig`, etc.) and `KubeAPIServerConfig.certExtraSANs`                                                                   | `KubeAPIServerConfig.extraArgs`, `KubeAuthenticationConfig` (unless OIDC audience differs), `KubeProxyConfig`, `KubeCoreDNSConfig`                                                                  |
| `patches/worker.yaml`       | `machine.ca`                                                                                                                                                                   | `SysctlConfig`, `SecurityProfileConfig`                                                                                                                                                             |

> [!TIP]
> For **new** clusters (`cl02tl`, `cl03tl`), `talosctl gen config --with-secrets ...` automatically generates tokens, CAs, `KubeClusterConfig`, and `DiscoveryIdentityConfig`. New clusters typically only need SANs, `validSubnets`, and any custom pod/service CIDRs in their cluster patches.

---

## 4. Context Isolation in `.mise/lib/talos.sh`

`infrastructure/mise.toml` sets `CLUSTER = "{{ env.CLUSTER | default(value='cl01tl') }}"` for Helm/Kube tasks. To prevent Talos commands from ever defaulting to production `cl01tl`:

1. **Explicit `TALOS_CLUSTER` selection**: `talos_require_cluster` reads `TALOS_CLUSTER` (or `--cluster <name>`) and **never** falls back to `CLUSTER`.
2. **Resolve cluster paths & variables**:
    - `TALOS_CLUSTER_DIR="${REPO_ROOT}/clusters/${TALOS_CLUSTER}/talos"`
    - `TALOS_INVENTORY="${TALOS_CLUSTER_DIR}/cluster.yaml"`
    - `TALOS_GEN_DIR="${TALOS_CLUSTER_DIR}/generated"`
    - Load `CLUSTER_NAME`, `CLUSTER_ENDPOINT`, `TALOS_VERSION`, `KUBERNETES_VERSION`, `TALOS_CONTEXT`, and `KUBE_CONTEXT` from `$TALOS_INVENTORY`.
3. **Context-pinned CLI wrappers**:
    - `talosctl()` injects `--context "$TALOS_CONTEXT"` for cluster/node RPCs (skipping local subcommands like `gen` and `validate`).
    - `kubectl()` injects `--context "$KUBE_CONTEXT"`.
4. **Patch & secret resolution in `talos_gen_config`**:
    - Decrypt `secrets.sops.yaml` to a `chmod 600` temp file (or generate dummy secrets when `TALOS_DUMMY_SECRETS=true`).
    - Resolve `@cluster/<p>` to `${TALOS_CLUSTER_DIR}/patches/<p>.yaml` (or `.sops.yaml`) and `<p>` to `talos/patches/<p>.yaml` (or `.sops.yaml`).

---

## 5. Task Script Updates

| Task                                    | Legacy Single-Cluster Assumption                                   | Monorepo Multi-Cluster Update                                                                                                          |
| :-------------------------------------- | :----------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| `talos:creds:kubeconfig`                | Hardcodes `-n 10.232.1.11` inline in `mise.toml`                   | Look up the first control plane IP via `cluster.yaml` and merge under `KUBE_CONTEXT`                                                   |
| `talos:creds:talosconfig`               | Points to `default-config/secrets.yaml` and writes `./talosconfig` | Decrypt `${TALOS_CLUSTER_DIR}/secrets.sops.yaml` and merge into `~/.talos/config` under `TALOS_CONTEXT`                                |
| `talos:cluster:workload-health`         | Unconditionally checks Ceph, CNPG, Garage, OpenBao, and pods       | Iterate over `.cluster.workload_checks[]` from `cluster.yaml` so `cl02tl`/`cl03tl` skip checks for operators they do not run           |
| `talos:node:upgrade`                    | Always invokes `node:promote-primaries` on worker nodes            | Gate `node:promote-primaries` on `cnpg` being present in `workload_checks`                                                             |
| `check:talos` / `talos:config:validate` | Validates profiles from a single `nodes.yaml`                      | Validate the selected `--cluster` when set; when unset, loop over all `clusters/*/talos/` directories using dummy secrets + Trivy scan |

---

## 6. Migration & Onboarding Sequence

### Phase 1 — Refactor `cl01tl` & Migrate into `infrastructure/` (Zero Diff)

1. Generate the host-only `age` keypair and update the recipient public key in `infrastructure/.sops.yaml`.
2. In the private `talos-config` repo, split `cl01tl`-specific blocks out of `patches/{common,controlplane,worker}.yaml`, audit all patches for inline secrets, and verify **zero diff** against live `cl01tl` nodes (`node:diff` on one control plane and one worker).
3. Encrypt `default-config/secrets.yaml` → `infrastructure/clusters/cl01tl/talos/secrets.sops.yaml` with `sops -e` and copy the sanitized `cluster.yaml`, patches, schematics, and `.mise/tasks/talos/` scripts into `infrastructure/` (no git history carried over).
4. Run `mise run check:talos`, `mise run check:bash`, and `mise run test` in `infrastructure/`, then verify zero diff on `cl01tl` from `infrastructure/` with `TALOS_CLUSTER=cl01tl`.
5. Archive or delete the private `talos-config` repository, and update `infrastructure/AGENTS.md` and the `talos` skill.

### Phase 2 — Onboard Additional Clusters (`cl02tl`, `cl03tl`)

1. Generate and SOPS-encrypt fresh cluster secrets directly on the host:
    ```bash
    talosctl gen secrets -o /tmp/secrets.yaml && \
      sops -e --input-type yaml --output-type yaml /tmp/secrets.yaml > clusters/cl02tl/talos/secrets.sops.yaml && \
      rm -f /tmp/secrets.yaml
    ```
2. Author `clusters/<name>/talos/cluster.yaml` (versions, contexts, `workload_checks`, profiles, nodes) and `clusters/<name>/talos/patches/common.yaml` (SANs, `validSubnets`, CIDRs).
3. Validate configs with `mise run check:talos --cluster cl02tl` (and `cl03tl`).
4. Generate and merge `talosconfig`, apply configs to nodes, bootstrap each cluster, and verify with `TALOS_CLUSTER=<name> mise run talos:cluster:health`.
