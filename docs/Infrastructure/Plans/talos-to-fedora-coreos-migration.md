---
title: Talos to Fedora CoreOS Migration Plan
description: Architecture and phased migration plan for moving the homelab from Talos Linux (cl01tl) to new Fedora CoreOS clusters cl02fd (Raspberry Pi 4) and cl03fd (Intel NUC)
icon: simple/fedora
---

<h1 align="center">Talos to Fedora CoreOS Migration Plan</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Phased architecture and migration plan for transitioning the homelab from Talos Linux (<code>cl01tl</code>) to the new Fedora CoreOS clusters <code>cl02fd</code> (Raspberry Pi 4) and <code>cl03fd</code> (Intel NUC).</figcaption>
</figure>

</br>


## Overview & Architectural Decisions

- **Tracking:** [INF-123](https://kaneo.alexlebens.dev/homelab/task/INF-123/migrate-cl01tl-and-cl02tl-from-talos-linux-to-fedora-coreos) (Kaneo)
- **Related Plans:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md) · [Raspberry Pi PXE Boot & Stateless Offload (originally named `cl02tl`, now `cl02fd`)](cl02tl-rpi-pxe-boot.md) · [Critical Service High Availability](worker-node-ha.md)
- **Related Configuration:** [Cilium BGP & UniFi Routing](../Configuration/bgp-routing.md) · [Synology Docker & GitOps Setup (ps02sn)](../Configuration/synology-docker.md)

This document outlines the plan to move the homelab from **Talos Linux** to **Fedora CoreOS (FCOS)** while keeping a low-maintenance, GitOps-driven, "bring your own stack" Kubernetes architecture (**Cilium** with BGP, **Cilium Gateway API** + **Traefik**, and **CoreDNS**).

Instead of upgrading `cl01tl` in place, the migration creates **new clusters with new identities** and retires the Talos ones. The `fd` suffix marks Fedora clusters (`tl` = Talos).

| Cluster | Hardware | Arch | Role | Status |
| :--- | :--- | :--- | :--- | :--- |
| `cl01tl` | 3 Intel NUCs installed (2 more NUCs not yet installed) | `amd64` | Current Talos production cluster; ArgoCD hub | **Retired** at the end of the migration |
| `cl02fd` | 5× Raspberry Pi 4 (3 control planes + 2 workers) | `arm64` | New FCOS pilot; stateless / out-of-band workloads | Built **first**, with no existing state to protect |
| `cl03fd` | 5× Intel NUC (3 control planes + 2 workers) | `amd64` | New FCOS production cluster; **ArgoCD hub** | Bootstrapped from the 2 spare NUCs, then grown with the `cl01tl` NUCs |
| *(future)* | Turing Pi | `arm64` | Additional spoke managed by the `cl03fd` hub | Not planned yet |

### Key Decisions

- **Target Operating System:** **Fedora CoreOS (FCOS)** chosen over Kairos and plain Debian for its long-term institutional backing (Fedora / Red Hat), large production install base, and automatic background OS patching (`rpm-ostree` + Zincati).
- **Hypervisor:** **Bare metal** on both Intel NUCs and Raspberry Pi 4s. Proxmox VE is skipped to avoid double OS maintenance, storage passthrough overhead, and lack of official Raspberry Pi support.
- **New clusters, not an in-place rebuild:** `cl02fd` is a no-risk pilot of the entire provisioning path (Butane → Ignition → K3s → Cilium → ArgoCD). `cl03fd` then runs next to `cl01tl` so every app has a rollback until cutover.
- **Kubernetes Layer:** **Stripped-down K3s (with embedded `etcd`)** or **upstream `kubeadm`**, with K3s favored for lower Day-2 upgrade overhead via the System Upgrade Controller (SUC). All bundled add-ons are disabled so the existing Cilium, Traefik and CoreDNS charts drop in cleanly.
- **Provisioning & Config Management:** Declarative **Butane → Ignition** configs stored in Git, with render-time secrets injected via **SOPS + `age`**. Both `cl02fd` Raspberry Pi 4s (via EDK2 UEFI + `ipxe-arm64.efi`) and `cl03fd` Intel NUCs (`ipxe.efi`) PXE boot from an out-of-band **Matchbox + `dnsmasq`** Compose stack on `ps02sn` (`10.232.1.61`).
- **GitOps topology:** **Hub and spoke.** The hub ArgoCD lives on `cl03fd` and manages `cl02fd` (and any future cluster) as spokes through label-driven ApplicationSets. Until `cl03fd` exists, `cl01tl`'s ArgoCD is the interim hub for `cl02fd`.
- **Storage on `cl03fd`:** **TopoLVM** replaces `local-path-provisioner` for node-local NVMe volumes; NFS mounts from `ps02sn` carry over unchanged; the **Rook-Ceph** question is tracked in [Storage](#4-storage-strategy).

```mermaid
flowchart TD
    UDM["UniFi UDM-Pro<br/>10.232.0.1 (AS 64512)<br/>DHCP Option 66/67 + BGP"] --> PXE["ps02sn (10.232.1.61)<br/>Matchbox + dnsmasq (Docker Compose)"]
    Git["Gitea (infrastructure)<br/>clusters/*/os Butane + SOPS"] -. Rendered .ign .-> PXE

    subgraph CL01["cl01tl (Talos, legacy)"]
        OLD["3 NUCs now<br/>Interim hub for cl02fd"]
    end

    subgraph CL02["cl02fd (5x Raspberry Pi 4, arm64)"]
        RPI["PXE boot via Matchbox<br/>3 CP (etcd) + 2 Workers"]
    end

    subgraph CL03["cl03fd (5x Intel NUC, amd64)"]
        NUC["PXE boot via Matchbox<br/>3 CP (etcd) + 2 Workers<br/>Hub ArgoCD"]
    end

    PXE -->|HTTP Ignition + Rootfs| RPI
    PXE -->|HTTP Ignition + Rootfs| NUC
    OLD -. interim .-> RPI
    NUC -->|hub to spoke| RPI
    NUC -. future .-> TP["Turing Pi cluster"]
    OB["OpenBao"] -. External Secrets .-> NUC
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

Both stripped K3s and `kubeadm` run 100% CNCF-conformant Kubernetes. Note that `kubeadm` and K3s nodes **cannot** be mixed inside the same cluster, though the hub **ArgoCD** can manage both kinds from the `infrastructure` / `infrastructure-manifests` GitOps repositories.

### Comparison at `cl03fd` Scale (5 NUCs, 500–1,000+ Pods)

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

### Mandatory Tuning for `cl03fd` Density (150–250 Pods per NUC)

1. **Embedded `etcd` on 3 of 5 NUCs:** Initialize 3 nodes as control-plane/`etcd` servers (`--cluster-init` on the first) on NVMe storage; the rest are workers. During the `cl03fd` bootstrap only a single server exists until more NUCs join. Never use SQLite at this scale.
2. **Raise `max-pods`:** Default `kubelet` limit is `110`, which is insufficient for `cl01tl`'s current ~500+ pods. Set `max-pods: 250` via `--kubelet-arg` or `KubeletConfiguration`.
3. **Size Pod CIDRs for churn:** Use a `/23` per node (510 IPs) in Cilium IPAM (`10.245.0.0/16` on `cl02fd`, `10.246.0.0/16` on `cl03fd`; see the [network plan](#multi-cluster-network-plan-proposed)) rather than `/24` so rolling updates never exhaust IPs.
4. **Raise Linux `inotify` limits & Harbor mirrors:** Configure higher `fs.inotify.max_user_watches` and `fs.inotify.max_user_instances` in Butane `sysctl` settings, and configure `containerd` registry mirrors pointing to **Harbor** so upstream pulls use the local proxy cache.

---


---

## 3. Repository Layout & Secret Management

Provisioning lives in the `infrastructure` repository next to what it provisions, following the existing convention (`clusters/<name>/` for cluster config, `hosts/<host>/<service>/` for per-machine Compose stacks). It replaces the host-only `talos-config/` workflow. Rendered Ignition files (`.ign`) are strictly gitignored.

```text
infrastructure/
├── os/fcos-base/                 # Shared Butane snippets for every FCOS cluster
│   ├── common.bu                 # SSH keys, NTP, sysctls, Harbor mirrors, Zincati defaults
│   ├── k3s-server.bu             # Stripped K3s control-plane unit & config
│   └── k3s-agent.bu              # Stripped K3s worker unit & config
├── clusters/
│   ├── cl01tl/                   # Legacy Talos cluster; frozen, then removed
│   ├── cl02fd/
│   │   ├── helm/                 # ArgoCD-synced charts (cluster-specific values)
│   │   ├── manifests/            # Generated (like cl01tl)
│   │   ├── api-versions.yaml
│   │   └── os/
│   │       ├── nodes/            # One .bu per node: hostname, static IP, disks
│   │       ├── cluster.env       # Non-secret vars (CIDRs, API endpoint, cluster name/id)
│   │       ├── secrets.sops.yaml # K3S_TOKEN, fallback password hash
│   │       └── dist/             # GITIGNORED: rendered .ign files
│   └── cl03fd/                   # Same shape as cl02fd
└── hosts/ps02sn/matchbox/        # compose.yaml, dnsmasq.conf, groups/, profiles/
```

- **`helm/`** is the only part ArgoCD reads. `clusters/cl01tl/helm/stack/templates/application-set.yaml` only scans `clusters/cl01tl/manifests/*`, confirming `clusters/*/os/` is ignored by ArgoCD.
- **`os/`** contains everything needed to get a node to a running K3s. Cluster-specific values (CIDRs, join endpoint, cluster name/id) come from `cluster.env` so the shared base stays generic.
- **Chart duplication:** start by copying charts per cluster (Cilium, CoreDNS, Traefik, cert-manager). Factor out a shared chart only once real repetition is visible, since Pi and NUC clusters will differ.
- **PXE stack** lives in `hosts/ps02sn/matchbox/`, like `hosts/ps02sn/garage/`, so Komodo Periphery deploys it from Git without a separate rsync step.

### Secret Injection & Render Pipeline

- Keep `${PLACEHOLDER}` variables in `.bu` files (e.g., `${K3S_TOKEN}`, fallback password hash).
- Store bootstrap secrets in `secrets.sops.yaml` using **SOPS + `age`** (using post-quantum `age1pq1...` recipients configured in `.sops.yaml`). SOPS is chosen over rendering from OpenBao because a rebuild must work while OpenBao is down.
- `age` (`1.4.0`), `sops` (`3.13.3`), and `butane` (`0.29.0`) are pinned in the infrastructure `mise.toml` (while `coreos-installer` is run on the host or via container when flashing).
- Render locally into `clusters/<cluster>/os/dist/` using `mise run fcos:render`:

```bash
mise run fcos:render cl02fd rpi-01
```

- CI validates all `clusters/*/os/nodes/*.bu` configs on pull requests via `.gitea/workflows/test-fcos.yaml` (`mise run check:fcos`), which pre-transpiles `os/fcos-base/*.bu` and renders each node with dummy secrets using `butane --strict`.

> [!WARNING]
> Never commit rendered `.ign` files under `clusters/*/os/dist/`. Add `/clusters/*/os/dist/` to `.gitignore`. They contain plaintext cluster join tokens and SSH/fallback credentials.

---

## 4. Storage Strategy

`cl01tl` uses three kinds of storage today. Each has a defined target on `cl03fd`.

| Storage | On `cl01tl` | On `cl03fd` | Migration approach |
| :--- | :--- | :--- | :--- |
| **NFS** (`ps02sn`) | NFS mounts | Unchanged | Add the new node IPs / subnet to the Synology NFS export rules; the PV definitions move with the app charts. |
| **`local-path-provisioner`** | Node-local directories | **TopoLVM** (LVM on NVMe) | Used specifically for node-local storage such as **Garage** and **CNPG**; restore PVC data from VolSync/backups into new TopoLVM-backed PVCs. |
| **Rook-Ceph** | Replicated block/fs | **Kept on `cl03fd`** | High migration difficulty; Ceph-backed apps remain on `cl01tl` until 3 OSD hosts are available on `cl03fd`. |

### TopoLVM

- TopoLVM provisions LVM logical volumes on a per-node volume group, with capacity-aware scheduling and online expansion, and replaces `local-path-provisioner` for node-local NVMe workloads such as **Garage** and **CNPG**. Like `local-path`, volumes are **node-local and not replicated**; protection comes from VolSync snapshots and CNPG replication/backups, and pods are pinned to the node holding their volume.
- Verify early on `cl02fd` or a spare NUC that `lvm2` is usable on FCOS, that `lvmd` can reach the host VG under **SELinux**, and that the Butane config creates the volume group on the secondary NVMe at first boot (`storage:` or a oneshot `systemd` unit). The root disk must stay out of the VG.

### Rook-Ceph (kept on `cl03fd`)

- **Rook-Ceph will be kept on `cl03fd`**, though this makes the cutover significantly harder because **a Ceph cluster cannot be moved between Kubernetes clusters in place**.
- Run Rook-Ceph on `cl03fd` only once at least 3 OSD hosts are joined (avoiding risky `size: 2` operation on the initial 2 spare NUCs). Ceph-backed apps stay on `cl01tl` until the third NUC joins `cl03fd`, and data moves via backup restore or copying into the fresh `cl03fd` Ceph cluster.

> [!CAUTION]
> When PXE-installing a NUC that currently holds Ceph OSDs or `local-path` data, exclude those data drives from `coreos-installer` target selection. Wipe them with `wipefs` / `sgdisk --zap-all` only once the data has been restored elsewhere.

---

## 5. GitOps: Hub-and-Spoke ArgoCD

- **Hub:** ArgoCD on `cl03fd`. **Spokes:** `cl02fd`, and later the Turing Pi cluster. Each spoke is registered as a cluster Secret carrying labels such as `env`, `arch` and `role`.
- **ApplicationSets** use a **cluster generator** (selecting on those labels) plus per-cluster values from `clusters/<name>/helm/<app>/`. Adding a cluster is a cluster Secret plus a folder, with no ApplicationSet changes.
- **Interim:** while `cl03fd` does not exist, `cl01tl`'s ArgoCD manages `cl02fd`. At cutover, `cl02fd` is re-registered in the `cl03fd` hub, which only changes the destination server.
- **Hub outage:** if the hub is down, syncs stop but workloads keep running. Keep the hub's root app and cluster Secrets restorable from Git and OpenBao.
- **Spoke credentials:** register spokes using a scoped ServiceAccount token over `https://<cluster>-api.alexlebens.dev:6443` and keep that credential in OpenBao.

### Multi-Cluster Network Plan (proposed)

Choose these now on `cl02fd` so `cl03fd` and any later cluster never need renumbering.

| Setting | `cl01tl` (existing) | `cl02fd` | `cl03fd` |
| :--- | :--- | :--- | :--- |
| Pod CIDR | `10.244.0.0/16` | `10.245.0.0/16` | `10.246.0.0/16` |
| Service CIDR | existing | unique, TBD | unique, TBD |
| Cilium `cluster.name` / `cluster.id` | n/a | `cl02fd` / `2` | `cl03fd` / `3` |
| BGP local ASN (peer: UDM-Pro `64512`) | `64513` | `64514` | `64515` |
| LoadBalancer IP pool | `10.234.0.30–10.234.0.39` | `10.237.0.0/24` (proposed) | `10.239.0.0/24` (proposed) |

### Node Networks (OpenTofu-managed UniFi)

Each new cluster gets its own routed network on the UDM-Pro. They are defined in `tofu/unifi/locals.tf` and applied through the `tofu-unifi-plan` / `tofu-unifi-apply` workflows, using the `filipowm/unifi` provider with an API key stored in OpenBao at `secret/nw01un/tofu`.

| Network | VLAN | Subnet | Gateway | Dynamic DHCP | Network boot |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `cl02fd` | `4` | `10.236.0.0/24` | `10.236.0.1` | `.100–.200` | On: `10.232.1.61` / `ipxe-arm64.efi` |
| `cl03fd` | `5` | `10.238.0.0/24` | `10.238.0.1` | `.100–.200` | On: `10.232.1.61` / `ipxe.efi` |
| `cl04fd` (placeholder for the Turing Pi cluster) | `6` | `10.240.0.0/24` | `10.240.0.1` | `.100–.200` | Off |

- Existing networks are Kitsune (VLAN 2, `10.230.0.0/24`) and Tanuki (VLAN 3, `10.232.0.0/22`, the current cluster network), all with domain `alexlebens.dev`. The new subnets and the sequential VLAN IDs 4–6 are **proposals** that do not overlap them; review before the first apply. Nodes use static or reserved addresses outside the dynamic range.
- The LoadBalancer pools (`10.237.0.0/24`, `10.239.0.0/24`) are not UniFi networks. They exist only as routes advertised by Cilium BGP.
- **Not covered by the provider:** BGP peering (the FRR configuration uploaded to the UDM-Pro) and, depending on the provider version, firewall rules. Add BGP neighbors for the new node IPs by hand until a supported path exists. Allow TFTP (`UDP/69`) and Matchbox (`TCP/8080`) from `cl03fd` to `ps02sn`, and node-to-OpenBao, Harbor and Gitea traffic, in the UniFi firewall.

---

## 6. `ps02sn` PXE Stack & Cross-Subnet Networking

To avoid circular dependencies with Harbor or any cluster during rebuilds, host the PXE stack out-of-band in **Docker Compose on `ps02sn`** (`10.232.1.61`, Synology RS2418RP+ NAS, managed via [Komodo Periphery](../Configuration/synology-docker.md)) from `hosts/ps02sn/matchbox/`. It serves both `cl02fd` (`aarch64`, `ipxe-arm64.efi` + Pi 4 EDK2 UEFI/TFTP firmware) and `cl03fd` (`amd64`, `ipxe.efi`).

### Components

- **Matchbox (`quay.io/poseidon/matchbox`):** Serves `.ign` files and kernel boot arguments over HTTP (`8080/TCP`) mapped by each node's **MAC address**.
- **`dnsmasq` (`network_mode: host`):** Serves TFTP (`UDP/69`) for `ipxe-arm64.efi` (`snponly.efi`), `autoexec.ipxe`, and Pi 4 UEFI firmware (`cl02fd`) as well as `ipxe.efi` (`cl03fd`). `autoexec.ipxe` runs on iPXE startup and chainloads `http://10.232.1.61:8080/boot.ipxe` over HTTP so UDM-Pro's static DHCP Option 67 does not loop, pulling the FCOS kernel, initramfs, and rootfs (`coreos.live.rootfs_url=http://10.232.1.61:8080/...`) from Matchbox.

### Cross-Subnet Setup (UDM-Pro)

- In **UniFi Network → Settings → Networks → Cluster VLAN → DHCP Service Management → Network Boot**, configure **DHCP Option 66** (`Next-Server = 10.232.1.61`) and **Option 67** (`Bootfile Name = ipxe.efi`), or use a DHCP relay / ProxyDHCP across separate VLANs.
- Allow **UDP 69** and **HTTP 8080/TCP** from cluster subnets to `ps02sn`, and permit `Established/Related` return traffic for TFTP high ports.

### Deployment & Rendered Ignition

The Compose stack is deployed from Git by Komodo. The rendered, secret-bearing `.ign` files are the exception: they are not in Git, so copy them to `/volume1/docker/matchbox/ignition/` on `ps02sn` after `mise run fcos:render` (using `scp -O`, since SFTP is disabled on Synology DSM, or `rsync` once enabled), and remove them once provisioning ends.

Verify from a cluster subnet:

```bash
tftp 10.232.1.61 -c get ipxe.efi
curl -fsS "http://10.232.1.61:8080/ignition?mac=<NODE_MAC>" | jq .ignition.version
```

---

## 7. Phased Migration Plan

An in-place OS upgrade from Talos to FCOS is not supported, so the migration builds new clusters and restores state.

### Phase 0: Networking (Completed)

1. Create the `tofu/unifi/` stack (provider, locals, workflows) and add an API key for the UDM-Pro to OpenBao at `secret/nw01un/tofu` (key `api_key`).
2. Review the VLAN IDs and subnets against the existing UniFi configuration, then plan and apply through the PR workflow.
3. Add firewall rules by hand (or via the provider if supported), add BGP neighbors for the new node IPs, and verify routing between the new networks, `ps02sn` (`10.232.1.61`) and the Cluster VLAN.

### Phase 1: Repository & Render Pipeline (Completed)

1. Create `os/fcos-base/` and `clusters/cl02fd/os/` in `infrastructure`, and add `/clusters/*/os/dist/` to `.gitignore`.
2. Write `common.bu` (SSH keys, NTP, Cilium/high-density sysctls, Harbor mirrors, Zincati) and the stripped K3s server/agent snippets.
3. Add `butane`, `sops`, and `age` to `mise.toml` (running `coreos-installer` on the host or via container when flashing), add the `fcos:render` task, and verify `butane --strict` renders clean `.ign` files. Add a CI check (`check:fcos` / `test-fcos.yaml`) that renders with dummy secrets.
4. Confirm ArgoCD/ApplicationSet paths only read `clusters/*/helm/`.

### Phase 2: `cl02fd` Raspberry Pi 4 Pilot

> [!NOTE]
> **Current Checkpoint (Resume Here)**
>
> - **Already staged on `ps02sn` (`/volume1/docker/matchbox/`):** Pi 4 EDK2 UEFI firmware (`RPI_EFI.fd`, `v1.54-rc`), `ipxe-arm64.efi`, `autoexec.ipxe`, Fedora CoreOS `45.20261118.3.1` `aarch64` PXE kernel/initramfs/rootfs, and rendered `ignition/rpi-01.ign`. UDM-Pro firewall rules are updated.
> - **Remaining before `rpi-01` PXE boots:**
>   1. Boot `rpi-01` once with temporary Raspberry Pi OS Lite to grab its wired MAC and set its EEPROM (`sudo rpi-eeprom-config --edit`: `BOOT_ORDER=0xf21`, `TFTP_PREFIX=0`), then reboot once to commit.
>   2. Replace the placeholder MAC in `hosts/ps02sn/matchbox/groups/cl02fd-rpi-01.json`.
>   3. Commit and merge so `tofu-unifi-apply` sets DHCP Options 66/67 on `cl02fd` and Komodo brings up `hosts/ps02sn/matchbox/` (confirm Synology's built-in TFTP service is off).
>   4. Insert a wiped SD card, plug `rpi-01` into a VLAN 4 (`cl02fd`) port, and power on.

1. Stand up `hosts/ps02sn/matchbox/` (Matchbox + `dnsmasq`), place Pi 4 EDK2 UEFI firmware + `ipxe-arm64.efi` + `autoexec.ipxe` in `/volume1/docker/matchbox/tftpboot/`, download FCOS `aarch64` PXE artifacts, and sync `rpi-01.ign`. After one-time Pi 4 EEPROM setup (`BOOT_ORDER=0xf21` for SD first / network fallback on blank SD, `TFTP_PREFIX=0`), PXE boot `rpi-01` to install FCOS onto its SD card or USB SSD.
2. Validate first boot, SELinux behavior, stripped K3s bootstrap, Cilium (with the unique CIDRs/ASN/cluster id above) and CoreDNS.
3. Observe at least one automatic **Zincati** update and reboot cycle.
4. Expand to the remaining Pis, and register `cl02fd` in `cl01tl`'s ArgoCD (the interim hub) through the new cluster-generator ApplicationSet.
5. Validate **TopoLVM** and the BGP/Gateway path on this cluster before relying on them at `cl03fd`.

### Phase 3: `cl02fd` Soak

Run non-critical stateless workloads on `cl02fd` for several weeks. Fix all findings in `os/fcos-base/` and the charts before touching production.

### Phase 4: `cl03fd` Bootstrap on the Spare NUCs

1. Stand up the **Matchbox + `dnsmasq`** stack in `hosts/ps02sn/matchbox/`, download FCOS `x86_64` PXE artifacts (`coreos-installer download -f pxe`), and configure UDM-Pro DHCP options and firewall rules.
2. PXE boot the **2 spare NUCs**: one **K3s server** (`--cluster-init`, a single-member `etcd` is valid) and one agent. Do not run a 2-member `etcd`.
3. Deploy Cilium, CoreDNS, TopoLVM, OpenBao + ESO and the **hub ArgoCD**. Re-register `cl02fd` in this hub.
4. **Freeze and verify backups:** VolSync snapshots in Garage S3 (`ps02sn`), CNPG Barman/S3 backups and OpenBao Raft snapshots. Do a test restore of each stateful app **before** migrating it.

### Phase 5: Staged Cutover from `cl01tl`

1. Move apps in dependency order: OpenBao + ESO, CNPG and databases, Harbor, Gitea, then the rest. Cut DNS over per app through external-dns so each has a rollback.
2. Gitea and Harbor are the highest risk. Before moving them, confirm what the out-of-cluster `hosts/ps10rp/gitea` copy actually covers.
3. When `cl03fd` runs everything, drain and wipe each `cl01tl` NUC one at a time, PXE install FCOS, and join it to `cl03fd`: first to reach 3 control planes, then as workers. Keep the node's data drives excluded from the installer.
4. If Rook-Ceph is kept, bring it up only once there are enough hosts for the configured `size`.
5. Rotate bootstrap tokens and lock down the Matchbox endpoint on `ps02sn`.

### Phase 6: Retire `cl01tl`

1. Remove `clusters/cl01tl/`, Talos plans and the `talos-config/` workflow.
2. Update `docs/` (cluster pages, the other plan documents, schedules) and close INF-123.

---

## 8. Day-2 Operations on Fedora CoreOS

- **Automatic OS Updates (Zincati):** Configure either staggered `periodic` maintenance windows per node (e.g., Sat/Sun/Mon at 02:00) or `fleet_lock` (Airlock/Kured) so `etcd` and Rook-Ceph quorum are never broken by simultaneous reboots.
- **Rollbacks:** The previous `rpm-ostree` deployment remains on disk. Roll back via GRUB or `sudo rpm-ostree rollback -r`.
- **Host Config Changes:** Ignition only runs on first boot. For rare Day-2 host tweaks, either update `/etc/` and mirror the change into `.bu` in Git, or reprovision the node via PXE on `ps02sn` (`cl03fd`) or reflash (`cl02fd`). Keep `rpm-ostree` layered packages to a minimum.
- **Kubernetes Upgrades:** Handled independently of FCOS—either automatically inside Kubernetes via Rancher's **System Upgrade Controller (SUC)** (if using K3s) or via an Ansible playbook (if using `kubeadm`).
- **Troubleshooting:** Use SSH, `journalctl -u kubelet` / `journalctl -u k3s`, and `toolbox enter` for privileged debugging tools without mutating the host. Check `ausearch -m avc` if custom `hostPath` mounts (e.g., `local-path` or Rook-Ceph) hit SELinux denials.
