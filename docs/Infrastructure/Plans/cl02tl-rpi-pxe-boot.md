---
title: Cluster PXE Install & cl02tl Stateless Offload
description: Architecture and implementation plan for PXE installing and recovering Talos nodes on cl01tl and cl02tl from ps02sn, building the 5-node Raspberry Pi cl02tl cluster, and offloading stateless workloads from cl01tl
icon: material/lan-connect
status: archived
completed: 2026-12-21
---

<h1 align="center">Cluster PXE Install &amp; cl02tl Stateless Offload</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>PXE installation and recovery for every Talos node, so no boot media, USB drives or KVM are needed, plus the 5-node Raspberry Pi 4 <code>cl02tl</code> cluster that offloads stateless/out-of-band workloads from <code>cl01tl</code>.</figcaption>
</figure>

</br>

## Overview

- **Tracking:** [INF-121](https://kaneo.alexlebens.dev/homelab/task/INF-121/cl02tl-raspberry-pi-pxe-boot-stateless-workload-offload) (Kaneo)
- **Prerequisite:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md) (`talos-config` refactored for `clusters/cl02tl/`)
- **Configuration Doc:** [PXE Boot & Recovery (ps02sn)](../Configuration/pxe-boot.md) (operational runbook)
- **Follow-Up Plan:** [cl02tl Platform Rollout & ps08rp/ps09rp Subsumption](cl02tl-platform-rollout.md) (post-bootstrap services, cross-cluster observability/secrets, and worker migration)
- **Related Plan:** [Talos Platform Roadmap & Medea OS](talos-medea-roadmap.md) (stay on Talos; Medea OS is the future path)

Once the two additional Intel NUCs join `cl01tl` (bringing `cl01tl` to a 5-NUC cluster: 3 NUC control planes + 2 dedicated NUC workers), the five retired Raspberry Pi 4 nodes will be repurposed into a dedicated ARM64 cluster (`cl02tl`: 3 control planes + 2 workers).

**Both clusters operate the same way:** Talos is **installed to local disk** and nodes **boot from disk first**, so state persists and a node never needs `ps02sn` to boot. PXE is used only to **install new nodes, rebuild wiped nodes, and recover broken ones**, and the PXE image is kept current with the cluster version.

This plan defines:

1. **PXE install & recovery** (`dnsmasq` + Caddy static HTTP on `ps02sn`) for `amd64` NUCs and `arm64` Raspberry Pis, with no boot media to flash, wipe or plug in.
2. **SD-Card & `etcd` Storage Strategy** for `cl02tl`, balancing disk wear against 8 GiB RAM limits and power-loss resilience.
3. **Upgrade and PXE currency** workflow: image upgrades with `talosctl upgrade`, and the PXE images updated alongside.
4. **Stateless Workload Offload List** identifying zero-PVC and out-of-band workloads from `cl01tl` to migrate to `cl02tl`.

**Hardware rollout order:**

1. Deploy `hosts/ps02sn/pxe/` and apply `tofu/unifi/` (`cl02tl`, `cl03tl`, and reserved `cl01tl` VLANs).
2. PXE-install the 2 new Intel NUCs into `cl01tl` on Tanuki (`v1.14.6`).
3. Drain and remove the remaining 2 Raspberry Pis from `cl01tl`.
4. Insert blank SD cards into all 5 Raspberry Pis, connect them to `cl02tl` (VLAN 5), and PXE-install `cl02tl`.

```mermaid
flowchart TD
    Factory["Talos Image Factory<br/>kernel + initramfs (amd64, arm64)"] -. pxe:sync .-> PXE["ps02sn (10.232.1.61)<br/>dnsmasq + static HTTP"]
    PXE -->|"install / recovery only"| NUC["cl01tl NUCs (amd64)<br/>boot disk first"]
    PXE -->|"install / recovery only"| RPI["cl02tl Pis (arm64)<br/>boot SD/USB first"]
    Git["Git: talos-config<br/>configs + version"] -->|"apply-config / talosctl upgrade"| NUC
    Git -->|"apply-config / talosctl upgrade"| RPI
```

---

## 1. Storage & SD-Card Endurance Design

Baseline measurements from existing `cl01tl` Raspberry Pi 4 nodes (`10.232.1.12`, 128 GB SD card):

| Path                  | Used (`cl01tl` RPi) | Notes                                                    |
| :-------------------- | :------------------ | :------------------------------------------------------- |
| `/var/lib/containerd` | `3.7 GB`            | Container images (Cilium, Envoy, kube-apiserver, etc.)   |
| `/var/lib/etcd`       | `652 MB`            | Full `cl01tl` etcd DB (expected ~100–200 MB on `cl02tl`) |
| `/var/lib/rook`       | `560 MB`            | Not present on `cl02tl` (no Rook-Ceph)                   |
| `/var/log`            | `132 MB`            | Container and system logs                                |

### Install Layout

Talos is installed to the node's local disk, so the boot partition, `STATE` (machine config + certs) and `EPHEMERAL` (`/var/lib/containerd`, logs, `etcd`) all persist across reboots and power loss.

- **2 Worker RPis**: SD card for everything. For stateless workloads, container images are written once, and ongoing disk I/O is low.
- **3 Control-Plane RPis**: `etcd` WAL `fsync` writes are continuous. Use **high-endurance SD cards** (e.g., Samsung PRO Endurance / SanDisk Max Endurance) or inexpensive **USB SSDs** (64–128 GB). Prefer USB SSDs for control planes.
- **Boot order**: SD card (or USB) first, network second (`BOOT_ORDER=0xf21`, see [Step 1](#step-1-configure-rpi-4-eeprom-boot-order-one-time-per-pi)).

> [!NOTE]
> Disk-installed Talos writes the OS only at install and upgrade time (A/B partitions), so OS wear is limited to those events. Steady-state wear comes from `etcd`, containerd and logs, which is why control planes get better media.

> [!IMPORTANT]
> Never run write-heavy local stateful workloads (CNPG, Rook-Ceph, Garage, Loki, Prometheus TSDB, Valkey) on SD-card-backed `cl02tl` nodes. All `cl02tl` workloads must be either strictly stateless or backed by external databases/S3 on `cl01tl` or `ps02sn`.

---

## 2. PXE Install & Recovery Procedure

The PXE stack runs **out-of-band** in Docker Compose on `ps02sn` (`10.232.1.61`, managed via [Komodo Periphery](../Configuration/synology-docker.md)) from `hosts/ps02sn/pxe/`, so cluster rebuilds never depend on Harbor or any Kubernetes cluster. It is only needed to install or recover nodes, and installed nodes boot from disk without it. Keep this layer **thin and replaceable** (see [portability principles](talos-medea-roadmap.md#design-for-portability)); it is OS-agnostic and can later boot a Medea OS image.

### Boot Chain (Install or Recovery)

```mermaid
sequenceDiagram
    participant N as Node (blank or wiped disk)
    participant DHCP as DHCP (UDM-Pro / dnsmasq proxy)
    participant TFTP as dnsmasq TFTP (ps02sn)
    participant HTTP as Static HTTP (ps02sn, 8080)
    participant Op as Operator / mise task
    N->>N: Disk empty, falls through to network
    N->>DHCP: DHCP (network boot)
    DHCP-->>N: next-server 10.232.1.61 (arch-specific bootfile)
    N->>TFTP: ipxe.efi (amd64) or RPI_EFI.fd + ipxe-arm64.efi (arm64)
    N->>HTTP: kernel + initramfs (current version)
    N->>N: Talos boots into RAM, maintenance mode
    Op->>N: talosctl apply-config --insecure (machine.install set)
    N->>N: Install to disk, reboot from disk
```

- **`dnsmasq` (`network_mode: host`)** serves TFTP (`UDP/69`) and proxyDHCP (`UDP/67,4011` on Tanuki): `ipxe.efi`, `ipxe-arm64.efi` (`snponly.efi`), static `autoexec.ipxe` (chaining to `http://10.232.1.61:8080/boot.ipxe`), and the Pi 4 EDK2 UEFI firmware (`RPI_EFI.fd`, needed because the Pi 4 EEPROM only speaks TFTP and cannot run iPXE directly).
- **Caddy static HTTP (`8080/TCP`)** serves Git-tracked `boot.ipxe` and `/talos/<version>/<arch>/{vmlinuz,initramfs.xz}`.
- **`boot.ipxe`** is the only file that pins the image. It selects the kernel and initramfs for the client architecture and boots them into maintenance mode.

### Config Delivery

The node boots into **maintenance mode**, and the config is **pushed** with `talosctl apply-config --insecure` from `talos-config` (for example, `CLUSTER=<cluster> mise run node:apply <node>`). The config includes `machine.install` (disk selector and installer image), so Talos installs itself and reboots from disk.

> [!NOTE]
> Machine configs contain the cluster CA and join tokens, so they are **never** served from `ps02sn`. Pushing keeps secrets off the PXE host, and the unauthenticated `talos.config` pull is not used. Because installs are rare, the manual push is acceptable. A node that is already installed ignores PXE entirely.

### Step 1: Configure RPi 4 EEPROM Boot Order (One-Time per Pi)

Boot each Raspberry Pi once into Raspberry Pi OS Lite (to read its wired MAC) and edit the EEPROM config:

```bash
sudo rpi-eeprom-config --edit
```

```ini
BOOT_ORDER=0xf21
TFTP_PREFIX=0
```

> [!NOTE]
> `BOOT_ORDER` is evaluated right-to-left: `1` = SD card, `2` = Network, `f` = restart loop. With `0xf21`, an installed SD card boots locally, and a **blank/wiped SD card** falls through to network boot. This is the disk-first behavior wanted for every node. `TFTP_PREFIX=0` lets all five Pis share one TFTP root. If using USB SSDs, add `4` (USB) to the order, e.g. `0xf241`.

Reboot once to commit the EEPROM change, and record each Pi's MAC address.

### Step 2: Set NUC Boot Order (`cl01tl`)

For each NUC, set the BIOS boot order to **internal NVMe first, network (UEFI IPv4 PXE) second**. An installed node boots locally and never touches PXE. Only a blank or wiped disk falls through to PXE.

### Step 3: Stage the PXE Stack on `ps02sn`

1. Confirm Synology's built-in TFTP service is **off** (it conflicts with `dnsmasq` on `UDP/69`).
2. Place in `/volume1/docker/pxe/tftpboot/`: `ipxe.efi`, `ipxe-arm64.efi`, Pi 4 EDK2 UEFI firmware (`start4.elf`, `fixup4.dat`, `RPI_EFI.fd`, `config.txt`), and a static `autoexec.ipxe` (`#!ipxe`, `dhcp`, `chain http://10.232.1.61:8080/boot.ipxe`). _(Migrate any already-staged files from `/volume1/docker/matchbox/tftpboot/`.)_
3. `hosts/ps02sn/pxe/schematics/{amd64,arm64}.yaml` define the NUC and RPi Image Factory schematics; the `pxe-sync` container automatically resolves their schematic IDs and downloads `vmlinuz` and `initramfs.xz` into `/volume1/docker/pxe/www/talos/<version>/<arch>/` on every deploy.
4. Deploy `hosts/ps02sn/pxe/` (`compose.yaml`, `dnsmasq.conf`, `boot.ipxe`, `sync.sh`, `schematics/`) via Komodo.

### Step 4: Configure Network Boot

| Network                           | How network boot is offered                                                                   | Why                                                                     |
| :-------------------------------- | :-------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------- |
| `cl02tl` (VLAN 5, dedicated)      | UniFi DHCP **Option 66** (`10.232.1.61`) and **Option 67** (`arm64` bootfile) on that network | The network is dedicated, so its DHCP can safely hand out boot options. |
| `cl01tl` (Tanuki, VLAN 3, shared) | `dnsmasq` in **proxyDHCP mode** on `ps02sn` (same L2 segment)                                 | Does not touch the shared UDM-Pro DHCP, and answers only PXE clients.   |

- **Firewall:** allow `UDP/69` and `TCP/8080` from the `cl02tl` network to `ps02sn`, and permit `Established/Related` return traffic for TFTP high ports.
- Verify from each network:

```bash
tftp 10.232.1.61 -c get ipxe-arm64.efi
curl -fsSI "http://10.232.1.61:8080/talos/<version>/arm64/vmlinuz"
```

### Step 5: Install a Node

1. Make sure the node's disk is blank (new node, or wiped for a rebuild) and connect Ethernet to the right network.
2. Power on. The node PXE boots Talos into maintenance mode.
3. Reserve a static DHCP IP in UniFi for the node and record it (with MAC, role and hostname) in `talos-config/clusters/<cluster>/cluster.yaml`.
4. Apply the config (`talosctl apply-config --insecure`). The node installs to disk and reboots from disk.

> [!CAUTION]
> **Protect data disks on `cl01tl`.** Set a disk selector in `machine.install` so the installer only touches the system disk, and never let a rebuild wipe Ceph OSD or `local-path` drives. Wipe those only after their data is restored elsewhere.

> [!WARNING]
> **Validate the Pi install path.** PXE boots the Pi through EDK2 UEFI, but a disk-installed Pi (`rpi_generic` overlay) boots through the Pi firmware and U-Boot. Confirm on the first Pi that the installed SD card boots on its own (EEPROM order `0xf21`) and the PXE path is only used for blank cards.

---

## 3. Bootstrapping `cl02tl` & Hub-Spoke ArgoCD Management

Instead of running a second ArgoCD instance on the resource-constrained Raspberry Pis, **`cl01tl`'s ArgoCD acts as the GitOps hub** managing both `cl01tl` and `cl02tl`.

```mermaid
flowchart LR
    Git["Gitea Repos<br/>infrastructure &amp; infrastructure-manifests"] --> Argo["ArgoCD Hub (cl01tl)"]
    Argo -->|Local In-Cluster| CL01["cl01tl<br/>clusters/cl01tl/"]
    Argo -->|Cluster Secret / TLS Auth| CL02API["cl02tl API<br/>cl02tl-api.alexlebens.dev:6443"]
    CL02API --> CL02["cl02tl (5x RPi 4)<br/>clusters/cl02tl/"]
    OB["OpenBao (cl01tl)"] -. External Secrets .-> CL02
```

### Cluster Isolation & Networking Defaults

Configure `clusters/cl02tl/` in `talos-config` (per [Talos Multi-Cluster Architecture](talos-multi-cluster.md)) with non-overlapping ranges so traffic can route cleanly between clusters:

- **Dedicated VLANs (`tofu/unifi/`):** `cl02tl` runs on its own routed UniFi network so network boot is scoped to it and inter-cluster traffic passes through UDM-Pro firewall rules. `cl01tl` (VLAN 4, for migrating `cl01tl` off Tanuki) and `cl03tl` (VLAN 6) are also provisioned in `tofu/unifi/`:

    | Network                       | VLAN | Subnet          | Gateway      | Dynamic DHCP | Network boot                         |
    | :---------------------------- | :--- | :-------------- | :----------- | :----------- | :----------------------------------- |
    | `cl01tl` _(migration target)_ | `4`  | `10.236.0.0/24` | `10.236.0.1` | `.100–.200`  | On: `10.232.1.61` (`ipxe.efi`)       |
    | `cl02tl`                      | `5`  | `10.238.0.0/24` | `10.238.0.1` | `.100–.200`  | On: `10.232.1.61` (`ipxe-arm64.efi`) |
    | `cl03tl`                      | `6`  | `10.240.0.0/24` | `10.240.0.1` | `.100–.200`  | On: `10.232.1.61` (`ipxe.efi`)       |

    These do not overlap Kitsune (VLAN 2, `10.230.0.0/24`) or Tanuki (VLAN 3, `10.232.0.0/22`). Nodes use static or reserved addresses outside the dynamic range. BGP peering (FRR on the UDM-Pro) and, depending on the provider version, firewall rules are **not** covered by the `filipowm/unifi` provider and are added by hand.

- **API Endpoint**: `https://cl02tl-api.alexlebens.dev:6443` (DNS A records pointing to the 3 `cl02tl` control-plane IPs via `external-dns`).
- **Non-overlapping identity**, chosen now so any later cluster never needs renumbering:

    | Setting                               | `cl01tl`                  | `cl02tl`                           |
    | :------------------------------------ | :------------------------ | :--------------------------------- |
    | Pod CIDR                              | `10.244.0.0/16`           | `10.245.0.0/16` (`/23` per node)   |
    | Service CIDR                          | existing                  | unique, TBD (e.g., `10.97.0.0/12`) |
    | Cilium `cluster.name` / `cluster.id`  | n/a                       | `cl02tl` / `2`                     |
    | BGP local ASN (peer: UDM-Pro `64512`) | `64513`                   | `64514`                            |
    | LoadBalancer IP pool                  | `10.234.0.30–10.234.0.39` | `10.237.0.0/24` (proposed)         |

### Inter-Cluster Security Model

1. **Least-Privilege Auth & TLS**:
    - **OpenBao (`cl02tl` → `cl01tl`)**: Dedicated Kubernetes auth mount (`auth/k8s-cl02tl`) with a scoped policy permitting read-only access strictly to `kv/cl02tl/*` over HTTPS (`https://openbao.alexlebens.dev`).
    - **ArgoCD (`cl01tl` → `cl02tl`)**: TLS to `cl02tl-api.alexlebens.dev:6443` authenticated by a dedicated `argocd-manager` ServiceAccount token stored in OpenBao.
    - **Harbor, S3 & External DBs**: Enforce HTTPS / `sslmode=verify-full` with per-app credentials scoped to `cl02tl`.
2. **UDM-Pro Inter-VLAN Allow-List** _(when using a dedicated `cl02tl` VLAN)_:
    - Allow `cl01tl` → `cl02tl`: TCP `6443` (ArgoCD → `cl02tl` API) and Prometheus scrape ports if needed.
    - Allow `cl02tl` → `cl01tl`: TCP `443` (internal Gateway for OpenBao, Harbor, Garage S3, Blackbox probes) plus any explicitly exposed DB ports.
    - Default-deny all other inter-VLAN traffic between `cl01tl` and `cl02tl`.
3. **Optional Cilium WireGuard / ClusterMesh**:
    - Enable Cilium transparent WireGuard encryption (`encryption.type: wireguard`) for encrypted node-to-node traffic; reserve Cilium ClusterMesh only if direct cross-cluster `ClusterIP` service discovery is needed later.

### Day-0 Bootstrap Sequence

1. **Generate & Apply Talos Configs**:
    - Generate `cl02tl` secrets and configs via `CLUSTER=cl02tl mise run config:gen`.
    - PXE boot all 5 Pis into maintenance mode, then apply `rpi-controlplane` to the 3 control-plane Pis and `rpi-worker` to the 2 worker Pis (`talosctl apply-config --insecure`). Each config sets `machine.install` so the node installs itself to its SD card or USB SSD and reboots from disk.
    - Run `talosctl bootstrap -n <cl02tl-cp1-ip>` on the first control plane and verify 3-member `etcd` quorum.
    - Fetch `cl02tl` kubeconfig (`CLUSTER=cl02tl mise run creds:kubeconfig`) and verify all 5 nodes register (initially `NotReady` until CNI is installed).
2. **Bootstrap Core Networking (One-Time Manual or Helm Bootstrap)**:
    - Install **Cilium** (with `k8sServiceHost: localhost`, `k8sServicePort: 7445`, native routing) and **CoreDNS** on `cl02tl` so all 5 nodes transition to `Ready`.
3. **Register `cl02tl` in `cl01tl` ArgoCD (Hub-Spoke)**:
    - Create a scoped `argocd-manager` ServiceAccount + `ClusterRoleBinding` (cluster-admin) on `cl02tl` and store its bearer token + `cl02tl` CA cert in **OpenBao** on `cl01tl`.
    - Sync an ArgoCD cluster Secret (`argocd.argoproj.io/secret-type: cluster`, `name: cl02tl`, `server: https://cl02tl-api.alexlebens.dev:6443`) into `cl01tl`'s `argocd` namespace via `ExternalSecret`.
4. **Enable `cl02tl` GitOps App-of-Apps**:
    - Structure `infrastructure/clusters/cl02tl/helm/` (mirroring `clusters/cl01tl/helm/`) and extend the Gitea render workflow to output `infrastructure-manifests/clusters/cl02tl/`.
    - Add a `cl02tl` root `Application` / `ApplicationSet` in `cl01tl` ArgoCD targeting destination `name: cl02tl` (`https://cl02tl-api.alexlebens.dev:6443`).
    - Let ArgoCD deploy the remaining `cl02tl` platform charts declaratively (`cert-manager`, `external-secrets` pointed at `cl01tl` OpenBao, `traefik` / Gateway API, `reloader`, `metrics-server`), followed by the offloaded stateless apps.

---

## 4. Upgrades & Keeping PXE Current

Installed nodes are upgraded **in place** with `talosctl upgrade` (A/B partitions, with `talosctl rollback` available), through the `talos-config` `mise` tasks. No in-cluster upgrade controller is used. PXE does not control the running version, but it must serve the **same version as the cluster** so that a node installed or recovered later does not join on an old image.

### Upgrade Procedure (per cluster)

1. **Bump the version in `talos-config`**: update `talos_version` (and `schematic` ID if extensions changed) in `clusters/<cluster>/cluster.yaml`, then run `CLUSTER=<cluster> mise run check`.
2. **Upgrade nodes** with `CLUSTER=<cluster> mise run node:upgrade <node>`, which runs `talosctl upgrade` with the Image Factory installer image:
    - Upgrade **one worker first** as a canary, and verify the version and `Ready`.
    - Upgrade the remaining workers, then the **control planes one at a time**, waiting for `etcd` quorum and `node:health` between each.
    - On `cl01tl`, follow the [worker HA tiers](worker-node-ha.md) and run the workload health checks between nodes.
3. **Kubernetes upgrade (if bumped)**: after all nodes are on the new Talos version, run `CLUSTER=<cluster> mise run cluster:upgrade-k8s` (dry-run), then `--apply`.
4. **Update PXE**: Renovate opens a PR updating `talos_version` in `hosts/ps02sn/pxe/boot.ipxe`. Merge it after upgrading the clusters; Komodo redeploys `hosts/ps02sn/pxe/` and `pxe-sync` automatically resolves `schematics/{amd64,arm64}.yaml`, downloads the new `vmlinuz` and `initramfs.xz`, and keeps the previous version for rollback.
5. **Rollback**: `talosctl rollback` on a node whose upgrade misbehaves.

```bash
SCHEMATIC="8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889"  # arm64 RPi (includes usb-audio-drivers); use the NUC schematic for amd64
VERSION="v1.15.0"
ARCH="arm64"
ASSET_DIR="/volume1/docker/pxe/www/talos/${VERSION}/${ARCH}"

mkdir -p "${ASSET_DIR}"
curl -fL "https://factory.talos.dev/image/${SCHEMATIC}/${VERSION}/kernel-${ARCH}" \
  -o "${ASSET_DIR}/vmlinuz"
curl -fL "https://factory.talos.dev/image/${SCHEMATIC}/${VERSION}/initramfs-${ARCH}.xz" \
  -o "${ASSET_DIR}/initramfs.xz"
```

### Keeping the PXE Image from Drifting

- Renovate tracks `talos_version` in `hosts/ps02sn/pxe/boot.ipxe` (`automerge: false`), so PXE bumps stay in lockstep with `talos_version` in `talos-config/clusters/*/cluster.yaml`.
- `pxe-sync` keeps the current version plus the single most recent previous version directory on `ps02sn`, so a recovery boot can fall back if the newest image misbehaves.

> [!TIP]
> This is also the path for [Medea OS](talos-medea-roadmap.md): a new image source and installer image in `cluster.yaml`, upgraded node by node with the same tasks (if Medea supports in-place upgrade from Talos).

---

## 5. Candidate Workloads to Offload from `cl01tl`

### Tier 1: Zero-PVC Stateless Workloads (Immediate Drop-In Moves)

Audited from live `cl01tl` Deployments with **zero PVCs** (all ARM64-compatible, minimal disk writes):

| Category                      | Workloads                                                                                                      | Benefit                                                            |
| :---------------------------- | :------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------- |
| **Out-of-Band Monitoring**    | `blackbox`, `unpoller`, `synology-snmp`, `speedtest-exporter`, `s3-exporter`, `shelly-plug`, `version-checker` | Continues probing and monitoring `cl01tl` during outages           |
| **Network, Relay & Ops**      | `cloudflare-ddns`, `postfix`, `headlamp`, `garage-a` _(UI for `ps02sn`)_                                       | Keeps DDNS, mail alerts, and K8s UI up during `cl01tl` maintenance |
| **Static Sites & Dashboards** | `homepage`, `docs`, `blog`, `web-assets`                                                                       | Pure static/stateless frontends                                    |
| **Stateless Web Utilities**   | `bentopdf`, `element-web`, `excalidraw`, `isponsorblocktv`, `omni-tools`, `whodb`                              | Frees pod slots on `cl01tl` with zero storage dependency           |

### Tier 2: Optional Stateless Frontends Backed by `cl01tl` DB / S3

Pure web frontends whose state lives entirely in PostgreSQL or S3 on `cl01tl` (zero SD-card writes on `cl02tl`, though they depend on `cl01tl` for database access):

- `donetick`, `freshrss`, `kaneo`, `memos`, `pipedash`, `reactive-resume`, `sparkyfitness`, `thingport`, `yamtrack`

### Keep on `cl01tl` (5× Intel NUCs)

- **AI / ML / Intel iGPU**: `llama-server`, `pocket-tts`, `immich`, `frigate`, `jellyfin`, `plex`, `tdarr`, `librechat`
- **Stateful Storage, DBs & Observability**: `rook-ceph`, `garage-b`, `harbor`, `loki`, `thanos`, `kube-prometheus-stack`, `elastic-operator`, `blocky`+PowerDNS, `home-assistant`, `vaultwarden`, `paperless-ngx`, `affine`, `outline`, `tubearchivist`, `languagetool`, `open-archiver`
- **CI & Media Pipeline**: `gitea` (`buildx-runner` + runners), `qbittorrent`, `slskd`, `sonarr*`, `radarr*`, `lidarr`, `bazarr`, `prowlarr`, `unpackerr`, `posterizarr`, `n8n`
