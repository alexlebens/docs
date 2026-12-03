---
title: Talos Config
description: Mise setup, machine config generation, node upgrades, and cluster checks for talos-config
icon: simple/talos
---

<h1 align="center">Talos Config — Mise Guide</h1>

</br>

[Repository](https://gitea.alexlebens.dev/alexlebens/talos-config){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Mise Docs](https://mise.jdx.dev/){ .md-button }

Reference for using [mise](https://mise.jdx.dev/) in the `talos-config` repository, covering machine configuration generation, validation, node-level diffs and upgrades, and cluster-wide operations.

> [!NOTE]
> `mise.toml` pins `CLUSTER_NAME` (`cl01tl`), `CLUSTER_ENDPOINT`, `TALOS_VERSION`, and `KUBERNETES_VERSION`, and defaults to `~/.talos/config` (override with `TALOSCONFIG=...` if needed).

---

## 1. Initial Setup

Install the pinned toolchain (`talosctl`, `kubectl`, `kubectl-cnpg`, `jq`, `yq`, `shellcheck`):

```bash
cd ~/projects/talos-config
mise install
```

Run `mise tasks` to list all available tasks.

---

## 2. Config Generation & Validation

```bash
# Generate machine config into generated/ for a node or profile
mise run config:gen <node|profile>

# Generate and validate configs for every profile
mise run config:validate

# Remove generated/ (contains secrets)
mise run config:clean
```

> [!WARNING]
> Files under `generated/` contain cluster secrets. Run `mise run config:clean` when finished inspecting generated configs.

---

## 3. Node Operations

```bash
# List node inventory with live Talos and Kubernetes versions
mise run node:list

# Dry-run apply-config for a node and show the diff
mise run node:diff <node>

# Generate and apply config to a node (waits for health)
mise run node:apply <node> [--mode auto|no-reboot|reboot|staged]

# Promote CloudNativePG primaries off a node and wait for switchover
mise run node:promote-primaries <node>

# Upgrade Talos image on a node (promotes CNPG primaries off worker nodes first), rebooting and waiting for health
mise run node:upgrade <node>

# Reboot a node and wait for it to return healthy
mise run node:reboot <node>

# Check health of a single node (fail-fast, or --wait)
mise run node:health <node>
mise run node:health -- <node> --wait
```

---

## 4. Cluster Operations & Credentials

```bash
# Check overall cluster health via talosctl + node Ready status (fail-fast, or --wait)
mise run cluster:health
mise run cluster:health -- --wait

# Check critical workloads (Rook-Ceph, CNPG, Garage, OpenBao, pods)
mise run cluster:workload-health
mise run cluster:workload-health -- --wait

# Rolling apply-config across all nodes (control planes first)
mise run cluster:apply

# Rolling Talos image upgrade across all nodes (control planes first)
mise run cluster:upgrade

# Upgrade Kubernetes to KUBERNETES_VERSION (dry-run by default)
mise run cluster:upgrade-k8s
mise run cluster:upgrade-k8s --apply
```

Regenerate or fetch credentials when needed:

```bash
# Regenerate talosconfig from default-config/secrets.yaml into ./talosconfig
mise run creds:talosconfig

# Fetch kubeconfig from the first control plane (10.232.1.15)
mise run creds:kubeconfig
```

---

## 5. Checks

```bash
# Run all checks (shellcheck + config:validate)
mise run check

# Lint .mise/lib/*.sh and .mise/tasks/*/* with shellcheck only
mise run check:shell
```
