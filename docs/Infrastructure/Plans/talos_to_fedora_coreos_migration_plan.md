---
title: Talos to Fedora CoreOS Migration Plan
description: Architecture and phased migration plan for moving the cl01tl (Intel NUC) and cl02tl (Raspberry Pi 4) clusters from Talos Linux to Fedora CoreOS
icon: simple/fedora
---

<h1 align="center">Talos to Fedora CoreOS Migration Plan</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Phased architecture and migration plan for transitioning the <code>cl01tl</code> (Intel NUC) and <code>cl02tl</code> (Raspberry Pi 4) clusters from Talos Linux to Fedora CoreOS.</figcaption>
</figure>

</br>

## Overview & Architectural Decisions

- **Tracking:** [INF-123](https://kaneo.alexlebens.dev/homelab/task/INF-123/migrate-cl01tl-and-cl02tl-from-talos-linux-to-fedora-coreos) (Kaneo)
- **Related Plans:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md) · [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md) · [Critical Service High Availability](worker-node-ha.md)
- **Related Configuration:** [Cilium BGP & UniFi Routing](../Configuration/bgp-routing.md) · [Synology Docker & GitOps Setup (ps02sn)](../Configuration/synology-docker.md)

This document outlines the plan to migrate the homelab's mixed **Intel NUC (`amd64`)** and **Raspberry Pi 4 (`arm64`)** Kubernetes infrastructure from **Talos Linux** to **Fedora CoreOS (FCOS)** while preserving a low-maintenance, GitOps-driven, "bring your own stack" Kubernetes architecture (**Cilium** with BGP, **Cilium Gateway API** + **Traefik**, and **CoreDNS**).

### Key Decisions

- **Target Operating System:** **Fedora CoreOS (FCOS)** chosen over Kairos and plain Debian for its long-term institutional backing (Fedora / Red Hat), large production install base, and automatic background OS patching (`rpm-ostree` + Zincati).
- **Hypervisor:** **Bare metal** on both Intel NUCs and Raspberry Pi 4s. Proxmox VE is skipped to avoid double OS maintenance, storage passthrough overhead for Rook-Ceph, and lack of official Raspberry Pi support.
- **Cluster Topology:** Two separate bare-metal clusters running a common FCOS base:
    - **`cl02tl` (`arm64`):** 5× Raspberry Pi 4 cluster (3 control planes + 2 workers; pilot target first, then stateless/out-of-band workloads offloaded from `cl01tl`).
    - **`cl01tl` (`amd64`):** 5× Intel NUC cluster (3 control planes + 2 workers, 32–64 GB RAM each, 150+ pods/node, hosting stateful storage, CNPG, OpenBao, Harbor, Gitea, and ArgoCD).
- **Kubernetes Layer:** **Stripped-down K3s (with embedded `etcd`)** or **upstream `kubeadm`**—with K3s favored for lower Day-2 upgrade overhead via the System Upgrade Controller (SUC), while disabling all bundled add-ons so existing Cilium, Traefik, and CoreDNS manifests drop in cleanly.
- **Provisioning & Config Management:** Declarative **Butane → Ignition** configs stored in Git, with render-time secrets injected via **SOPS + `age`** (or fetched from **OpenBao** on the host). Intel NUCs on `cl01tl` will PXE boot from an out-of-band **Matchbox + `dnsmasq`** Docker Compose stack on `ps02sn` (`10.232.1.61`); Raspberry Pi 4s on `cl02tl` will be flashed directly (or netbooted via U-Boot/EDK2 UEFI).

```mermaid
flowchart TD
    UDM["UniFi UDM-Pro<br/>10.232.0.1 (AS 64512)<br/>DHCP Option 66/67 + BGP"] --> PXE["ps02sn (10.232.1.61)<br/>Matchbox + dnsmasq (Docker Compose)"]
    Git["Gitea (infrastructure)<br/>os/fcos/ Butane + SOPS/OpenBao"] -. Rendered .ign .-> PXE

    subgraph CL02["cl02tl (5x Raspberry Pi 4, arm64 — Pilot)"]
        RPI["Direct Flash / UEFI<br/>3 CP (etcd) + 2 Workers"]
    end

    subgraph CL01["cl01tl (5x Intel NUC, amd64 — 10.232.0.0/22)"]
        NUC["PXE Boot via Matchbox<br/>3 CP (etcd) + 2 Workers"]
    end

    PXE -->|HTTP Ignition + Rootfs| NUC
    Argo["ArgoCD Hub (cl01tl)"] -->|Local| NUC
    Argo -->|cl02tl-api.alexlebens.dev:6443| RPI
    OB["OpenBao (cl01tl)"] -. External Secrets .-> NUC
    OB -. External Secrets .-> RPI
```

---

## 1. Alternatives Evaluated

| Option | Governance / Backing | Immutability | NUC + RPi 4 Support | Day-2 Maintenance | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fedora CoreOS (FCOS)** | Fedora / Red Hat | Full (`rpm-ostree`) | Official (Pi 4 needs one-time U-Boot/UEFI) | Low (Zincati auto-updates) | **Selected** — best long-term stability and adoption. |
| **Kairos (Debian-based)** | CNCF Sandbox (Spectro Cloud / Mirantis) | Full (OCI image A/B) | Official turnkey for both | Very Low (K8s-native upgrades) | **Runner-up** — great workflow, but more moving pieces and smaller adoption. |
| **openSUSE MicroOS** | openSUSE | Full (Btrfs snapshots) | Good for both | Low (nightly transactional updates) | Viable, but less familiar than Fedora. |
| **Plain Debian** | Debian Project | Mutable (`apt`) | Native for both | Medium (Ansible / `unattended-upgrades`) | Fallback if immutable OS tooling proves unnecessary. |
| **Flatcar Container Linux** | CNCF Incubating | Partial (`/usr` A/B) | Great on NUCs; unofficial on RPi | Low on x86; clunky on Pi | Skipped due to weak RPi support. |

---

## 2. Kubernetes Layer: Stripped K3s vs. Upstream `kubeadm`

Both stripped K3s and `kubeadm` run 100% CNCF-conformant Kubernetes. Note that `kubeadm` and K3s nodes **cannot** be mixed inside the same cluster, though `cl01tl`'s **ArgoCD** hub can manage both `cl01tl` and `cl02tl` from the `infrastructure` / `infrastructure-manifests` GitOps repositories.

### Comparison at `cl01tl` Scale (5 NUCs, 500–1,000+ Pods)

| Dimension | Stripped K3s (Embedded `etcd`) | Upstream `kubeadm` |
| :--- | :--- | :--- |
| **Control Plane** | Single `k3s` binary (API, scheduler, controller-manager, `etcd`, `containerd`) | Isolated static pods in `/etc/kubernetes/manifests/` |
| **TLS Certs** | Automated rotation | Managed via `kubeadm certs renew` |
| **Upgrades** | Declarative inside K8s via System Upgrade Controller (SUC) | Node-by-node `kubeadm upgrade` (manual or Ansible) |
| **Blast Radius** | Restarting `k3s` bounces all control-plane components on that node | Individual static pods restart independently |
| **Scaling Ceiling** | Easily handles 5 nodes / 1,000+ pods when backed by `etcd` | Identical upstream scaling |

### Required Configuration for Bare Control Plane (Zero Bundled Add-ons)

- **If using stripped K3s (`/etc/rancher/k3s/config.yaml`):**

```yaml
flannel-backend: none
disable-network-policy: true
disable-kube-proxy: true
disable:
  - traefik
  - servicelb
  - coredns
  - local-storage
```

- **If using `kubeadm`:**

```bash
sudo kubeadm init --config kubeadm-config.yaml \
  --skip-phases=addon/kube-proxy,addon/coredns
```

### Mandatory Tuning for `cl01tl` Density (150–250 Pods per NUC)

1. **Embedded `etcd` on 3 of 5 NUCs:** Initialize 3 NUCs as control-plane/`etcd` nodes (`--cluster-init` in K3s) on NVMe storage; join the remaining 2 NUCs as workers. Never use SQLite at this scale.
2. **Raise `max-pods`:** Default `kubelet` limit is `110`, which is insufficient for `cl01tl`'s ~500+ pods. Set `max-pods: 250` via `--kubelet-arg` or `KubeletConfiguration`.
3. **Size Pod CIDRs for churn:** Use a `/23` per node (510 IPs) in Cilium IPAM (`10.244.0.0/16` on `cl01tl`, `10.245.0.0/16` on `cl02tl`) rather than `/24` so rolling updates never exhaust IPs.
4. **Raise Linux `inotify` limits & Harbor mirrors:** Configure higher `fs.inotify.max_user_watches` and `fs.inotify.max_user_instances` in Butane `sysctl` settings, and configure `containerd` registry mirrors pointing to **Harbor** (`cl01tl`) so upstream pulls use the local proxy cache.

---

## 3. Repository Structure & Secret Management

Keep OS provisioning inside the `infrastructure` repository under `os/fcos/` (replacing the host-only `talos-config/` workflow), while ensuring rendered Ignition files (`.ign`) are strictly gitignored.

```text
infrastructure/
└── os/fcos/
    ├── base/
    │   ├── common.bu          # SSH keys, NTP, sysctls, Harbor mirrors, Zincati defaults
    │   ├── k3s-server.bu      # Stripped K3s control-plane unit & config
    │   └── k3s-agent.bu       # Stripped K3s worker unit & config
    ├── clusters/
    │   ├── cl02tl/
    │   │   ├── rpi-01.bu      # Hostname, static IP, storage, imports base/*.bu
    │   │   └── secrets.sops.yaml
    │   └── cl01tl/
    │       ├── talos-8k1-aii.bu  # (or new FCOS hostname) static IP, storage, imports base/*.bu
    │       └── secrets.sops.yaml
    ├── dist/                  # GITIGNORED: rendered .ign files with secrets
    └── pxe/                   # ps02sn PXE stack (compose.yaml, dnsmasq.conf, matchbox/)
```

### Secret Injection & Render Pipeline

- Keep `${PLACEHOLDER}` variables in `.bu` files (e.g., `${K3S_TOKEN}`, fallback password hash).
- Store bootstrap secrets encrypted in `secrets.sops.yaml` using **SOPS + `age`** (or fetch from **OpenBao** at `https://openbao.alexlebens.dev` via `bao kv get` on the host during rendering).
- Render locally into `os/fcos/dist/`:

```bash
sops exec-env secrets.sops.yaml \
  'envsubst < clusters/cl02tl/rpi-01.bu | butane --strict --files-dir base/ > dist/rpi-01.ign'
```

> [!WARNING]
> Never commit rendered `.ign` files under `os/fcos/dist/` to Git—they contain plaintext cluster join tokens and SSH/fallback credentials.

---

## 4. `ps02sn` PXE Stack & Cross-Subnet Networking

To avoid circular dependencies with Harbor or `cl01tl` during cluster rebuilds, host the PXE stack out-of-band in **Docker Compose on `ps02sn`** (`10.232.1.61`, Synology RS2418RP+ NAS, managed via [Komodo Periphery](../Configuration/synology-docker.md)).

### Components

- **Matchbox (`quay.io/poseidon/matchbox`):** Serves `.ign` files and kernel boot arguments over HTTP (`8080/TCP`) mapped by each node's **MAC address**.
- **`dnsmasq` (`network_mode: host`):** Serves TFTP (`UDP/69`) for the initial `ipxe.efi` bootloader, which immediately chainloads to Matchbox over HTTP for the large FCOS kernel, initramfs, and rootfs (`coreos.live.rootfs_url=http://10.232.1.61:8080/...`).

### Cross-Subnet Setup (UDM-Pro VLANs & `ps02sn`)

- In **UniFi Network → Settings → Networks → Cluster VLAN → DHCP Service Management → Network Boot** on the **UDM-Pro** (`10.232.0.1`), configure **DHCP Option 66** (`Next-Server = 10.232.1.61`) and **Option 67** (`Bootfile Name = ipxe.efi`), or configure an **IP Helper / DHCP Relay** if using ProxyDHCP across separate `cl01tl` / `cl02tl` VLANs.
- Allow **UDP port 69** and **HTTP (`8080/TCP`)** from cluster subnets to `ps02sn` (`10.232.1.61`), ensuring `Established/Related` return traffic is permitted for TFTP high ports.

### Declarative `ps02sn` Deployment Workflow

Treat `/volume1/docker/pxe/` on `ps02sn` as a deploy target driven from Git (or via Komodo Periphery):

```bash
# 1. Sync PXE configs and rendered Ignition files
rsync -avz --delete os/fcos/pxe/ ps02sn:/volume1/docker/pxe/
rsync -avz --delete os/fcos/dist/ ps02sn:/volume1/docker/pxe/ignition/

# 2. Apply container updates
ssh ps02sn "cd /volume1/docker/pxe && docker compose up -d"
```

Verify from a cluster subnet:

```bash
tftp 10.232.1.61 -c get ipxe.efi
curl -fsS "http://10.232.1.61:8080/ignition?mac=<NODE_MAC>" | jq .ignition.version
```

---

## 5. Phased Migration Plan

An in-place OS upgrade from Talos Linux to Fedora CoreOS is not supported. Migration will be performed as a phased rebuild and state restore.

### Phase 1: Repository & Render Pipeline

1. Create `os/fcos/` in the `infrastructure` repository and add `os/fcos/dist/` to `.gitignore`.
2. Write `base/common.bu` (SSH keys, NTP, Cilium/high-density sysctls, Harbor registry mirrors, Zincati config) and stripped K3s bootstrap snippets.
3. Configure SOPS + `age` (or OpenBao host rendering) and verify `butane --strict` renders clean `.ign` files.

### Phase 2: Raspberry Pi 4 Pilot (`cl02tl`)

1. Flash one Raspberry Pi 4 boot drive (high-endurance SD card or USB SSD for `etcd` control-plane durability) directly using `coreos-installer` + U-Boot/EDK2 UEFI firmware (`RPI_EFI.fd`) and the rendered `rpi-01.ign` (skipping ARM64 PXE complexity for the initial pilot).
2. Validate first boot, SELinux behavior, stripped K3s bootstrap, Cilium networking, and CoreDNS.
3. Let the pilot run and observe at least one automatic **Zincati** OS update and reboot cycle.
4. Expand to the remaining 4 Raspberry Pi 4s (including `talos-9dl-v0b` and `talos-e85-fhl` once retired from `cl01tl`) and register `cl02tl` in `cl01tl`'s ArgoCD hub (`https://cl02tl-api.alexlebens.dev:6443`).

### Phase 3: `ps02sn` PXE Stack

1. Stand up the containerized **Matchbox + `dnsmasq`** stack on `ps02sn` (`10.232.1.61`).
2. Download FCOS `x86_64` PXE artifacts (`coreos-installer download -f pxe`) into `assets/`.
3. Configure UDM-Pro DHCP Options 66/67 and firewall rules for the `cl01tl` subnet (`10.232.0.0/22`), and verify TFTP + Matchbox HTTP endpoints.

### Phase 4: Main Intel NUC Cluster Cutover (`cl01tl`)

1. **Freeze & verify backups:** Confirm **VolSync** PVC backups in **Garage S3** (`ps02sn`), **CloudNativePG** Barman/S3 snapshots, and **OpenBao** Raft snapshots are current and restorable. Record Pod CIDR (`10.244.0.0/16`), Service CIDR, and Cilium BGP LoadBalancer IP pool (`10.234.0.30–10.234.0.39`).
2. **Provision NUCs:** PXE boot the 5 Intel NUCs (starting from current NUCs `talos-8k1-aii`, `talos-cp0-5ig`, `talos-v3c-hef` plus the 2 expansion NUCs) to auto-install FCOS to their local NVMe boot drives.
    > [!CAUTION]
    > Ensure secondary **Rook-Ceph** OSD and `local-path` storage drives on the Intel NUCs are explicitly excluded from `coreos-installer` target selection. Wipe old OSDs with `wipefs` / `sgdisk --zap-all` only if intentionally rebuilding Rook-Ceph from scratch.
3. **Bootstrap control plane:** Initialize the 3 control-plane/`etcd` NUCs and join the 2 worker NUCs.
4. **Restore core plumbing & GitOps:** Deploy **Cilium** (`kubeProxyReplacement: true`, BGP peering ASN `64513` ↔ UDM-Pro `64512`), **CoreDNS**, **Rook-Ceph** / `local-path`, **OpenBao** + **ESO**, and **ArgoCD**. Reconcile **Cilium Gateway API**, **Traefik**, and stateless workloads, then restore CNPG databases and stateful PVCs via VolSync.
5. **Lock down provisioning:** Rotate bootstrap tokens and disable or restrict the Matchbox HTTP endpoint on `ps02sn` once provisioning is complete.

---

## 6. Day-2 Operations on Fedora CoreOS

- **Automatic OS Updates (Zincati):** Configure either staggered `periodic` maintenance windows per node (e.g., Sat/Sun/Mon at 02:00) or `fleet_lock` (Airlock/Kured) so `etcd` and Rook-Ceph quorum are never broken by simultaneous reboots.
- **Rollbacks:** The previous `rpm-ostree` deployment remains on disk. Roll back via GRUB or `sudo rpm-ostree rollback -r`.
- **Host Config Changes:** Ignition only runs on first boot. For rare Day-2 host tweaks, either update `/etc/` and mirror the change into `.bu` in Git, or reprovision the node via PXE on `ps02sn`. Keep `rpm-ostree` layered packages to a minimum.
- **Kubernetes Upgrades:** Handled independently of FCOS—either automatically inside Kubernetes via Rancher's **System Upgrade Controller (SUC)** (if using K3s) or via an Ansible playbook (if using `kubeadm`).
- **Troubleshooting:** Use SSH, `journalctl -u kubelet` / `journalctl -u k3s`, and `toolbox enter` for privileged debugging tools without mutating the host. Check `ausearch -m avc` if custom `hostPath` mounts (e.g., `local-path` or Rook-Ceph) hit SELinux denials.
