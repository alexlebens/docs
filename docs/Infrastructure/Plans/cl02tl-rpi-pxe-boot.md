---
title: cl02tl Raspberry Pi PXE Boot & Stateless Offload
description: Architecture and implementation plan for netbooting the 5-node Raspberry Pi cl02tl Talos cluster over TFTP/PXE and offloading stateless workloads from cl01tl
icon: material/lan-connect
---

<h1 align="center">cl02tl Raspberry Pi PXE Boot &amp; Stateless Offload</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Network-booting the 5-node Raspberry Pi 4 <code>cl02tl</code> Talos Linux cluster to eliminate OS SD-card writes and offload stateless/out-of-band workloads from <code>cl01tl</code>.</figcaption>
</figure>

</br>

## Overview

- **Tracking:** [INF-121](https://kaneo.alexlebens.dev/homelab/task/INF-121/cl02tl-raspberry-pi-pxe-boot-stateless-workload-offload) (Kaneo)
- **Prerequisite:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md) (`talos-config` refactored for `clusters/cl02tl/`)

Once the two additional Intel NUCs join `cl01tl` (bringing `cl01tl` to a 5-NUC cluster: 3 NUC control planes + 2 dedicated NUC workers), the five retired Raspberry Pi 4 nodes will be repurposed into a dedicated ARM64 cluster (`cl02tl`: 3 control planes + 2 workers).

This plan defines:

1. **PXE / TFTP Network Booting** for all five Raspberry Pi 4 nodes so Talos OS runs purely from RAM over the network and never requires re-flashing SD cards for upgrades.
2. **SD-Card & `etcd` Storage Strategy** balancing minimal disk wear against 8 GiB RAM limits and power-loss resilience.
3. **Stateless Workload Offload List** identifying zero-PVC and out-of-band workloads from `cl01tl` to migrate to `cl02tl`.

```mermaid
flowchart TD
    UDM["UniFi UDM-Pro<br/>DHCP Option 66 (Next-Server)"] --> TFTP["TFTP Server<br/>ps02sn or ps10rp (/tftpboot)"]
    Factory["Talos Image Factory<br/>vmlinuz-arm64 + initramfs-arm64.xz"] -. Manual / Automated Sync .-> TFTP

    subgraph CL02["cl02tl (5x Raspberry Pi 4, ARM64)"]
        CP1["CP 1 (Talos in RAM)<br/>STATE + EPHEMERAL/etcd on Disk"]
        CP2["CP 2 (Talos in RAM)<br/>STATE + EPHEMERAL/etcd on Disk"]
        CP3["CP 3 (Talos in RAM)<br/>STATE + EPHEMERAL/etcd on Disk"]
        W1["Worker 1 (Talos in RAM)<br/>STATE + EPHEMERAL on SD"]
        W2["Worker 2 (Talos in RAM)<br/>STATE + EPHEMERAL on SD"]
    end

    TFTP --> CP1
    TFTP --> CP2
    TFTP --> CP3
    TFTP --> W1
    TFTP --> W2
```

---

## 1. Storage & SD-Card Endurance Design

Baseline measurements from existing `cl01tl` Raspberry Pi 4 nodes (`10.232.1.12`, 128 GB SD card):

| Path                  | Used (`cl01tl` RPi) | Notes                                                  |
| :-------------------- | :------------------ | :----------------------------------------------------- |
| `/var/lib/containerd` | `3.7 GB`            | Container images (Cilium, Envoy, kube-apiserver, etc.) |
| `/var/lib/etcd`       | `652 MB`            | Full `cl01tl` etcd DB (expected ~100–200 MB on `cl02tl`) |
| `/var/lib/rook`       | `560 MB`            | Not present on `cl02tl` (no Rook-Ceph)                 |
| `/var/log`            | `132 MB`            | Container and system logs                              |

### Recommended Partition Split

- **Talos OS (kernel + squashfs rootfs)**: Loaded over TFTP into RAM on every boot — **zero OS/boot writes** to SD cards.
- **`STATE` (machine config + certs)**: Stored on local SD card (~100 MB, written only on `apply-config`).
- **`EPHEMERAL` (`/var/lib/containerd`, logs, `etcd`)**:
    - **2 Worker RPis**: Keep `EPHEMERAL` on SD cards. For stateless read-only workloads, container images are written once and ongoing disk I/O is negligible. Keeping `~3–4 GB` of images on disk preserves the Pi's 8 GiB RAM for pods.
    - **3 Control-Plane RPis**: Do **not** run `etcd` in RAM (`tmpfs`), as a simultaneous power loss or UPS shutdown would wipe `etcd` and require re-bootstrapping `cl02tl`. Keep `EPHEMERAL`/`etcd` on **high-endurance SD cards** (e.g., Samsung PRO Endurance / SanDisk Max Endurance) or inexpensive **USB SSDs** (64–128 GB) to absorb continuous `etcd` WAL `fsync` writes.

> [!IMPORTANT]
> Never run write-heavy local stateful workloads (CNPG, Rook-Ceph, Garage, Loki, Prometheus TSDB, Valkey) on SD-card-backed `cl02tl` nodes. All `cl02tl` workloads must be either strictly stateless or backed by external databases/S3 on `cl01tl` or `ps02sn`.

---

## 2. PXE / TFTP Boot Setup Procedure

Raspberry Pi 4 EEPROM bootloaders do not speak standard x86 PXE directly; they boot over **TFTP** via DHCP Option 66.

### Step 1: Configure RPi 4 EEPROM Boot Order (One-Time per Pi)

Boot each Raspberry Pi once into Raspberry Pi OS (or rescue media) and edit the EEPROM config:

```bash
sudo rpi-eeprom-config --edit
```

Set network boot first with SD fallback, and disable per-serial TFTP prefixes so all 5 Pis share one `/tftpboot` directory:

```ini
BOOT_ORDER=0xf12
TFTP_PREFIX=0
```

> [!NOTE]
> `BOOT_ORDER` is evaluated right-to-left: `2` = Network (TFTP), `1` = SD card, `f` = restart loop.

### Step 2: Host the TFTP Boot Directory (`ps02sn` or `ps10rp`)

Enable Synology's built-in TFTP service (**Control Panel → File Services → TFTP**) on `ps02sn` (`10.232.1.61`) or deploy a lightweight TFTP container on `ps10rp`, serving `/tftpboot/` with:

1. **Raspberry Pi 4 boot firmware** (from `raspberrypi/firmware` or Talos `rpi_generic` boot partition):
    - `start4.elf`
    - `fixup4.dat`
    - `bcm2711-rpi-4-b.dtb`
    - `overlays/`
2. **Talos `arm64` kernel & initramfs** downloaded from [factory.talos.dev](https://factory.talos.dev) using the RPi schematic (`070e27760c2adc547b8942693b3465d10f6b5b3333df5406fafd969ccc0c6d9f`):
    - `vmlinuz-arm64`
    - `initramfs-arm64.xz`
3. **`config.txt`**:

```ini
arm_64bit=1
kernel=vmlinuz-arm64
initramfs initramfs-arm64.xz followkernel
enable_uart=1
gpu_mem=16
```

4. **`cmdline.txt`** (single line):

```text
talos.platform=metal console=tty1 console=ttyAMA0,115200 slab_nomerge pti=on init_on_alloc=1 init_on_free=1
```

### Step 3: Configure UniFi DHCP Option 66

In **UniFi Network → Settings → Networks → Cluster VLAN → DHCP Service Management → Network Boot**:

- **Enable Network Boot**
- **Server**: `<TFTP host IP>` (e.g., `10.232.1.61` for `ps02sn`)
- **Filename**: `start4.elf` *(RPi 4 uses Option 66 to locate the TFTP server and automatically requests `start4.elf` and `config.txt`)*

### Step 4: Initial OS Boot

1. Insert a wiped SD card (or USB SSD) into each Pi for `STATE` + `EPHEMERAL`, connect Ethernet and power.
2. Each Pi fetches `vmlinuz-arm64` + `initramfs-arm64.xz` into RAM and enters Talos maintenance mode.
3. Reserve static DHCP IPs for all 5 Pis in UniFi and record them in `talos-config/clusters/cl02tl/cluster.yaml`.

> [!TIP]
> **Optional HTTPS/iPXE alternative**: If you prefer pulling Talos images directly from `https://pxe.factory.talos.dev/pxe/<schematic-id>/<version>/metal-arm64` over HTTPS instead of updating local TFTP files, place RPi 4 UEFI firmware (`RPI_EFI.fd`) and `ipxe.efi` in `/tftpboot/` to chainload iPXE.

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

- **Dedicated VLAN (Recommended)**: Place `cl02tl` on its own UniFi VLAN/subnet so DHCP Option 66 (RPi TFTP boot) is scoped exclusively to `cl02tl` and inter-cluster traffic passes through UDM-Pro firewall rules. *(Alternatively, carve out a dedicated IP block such as `10.232.2.11–15` inside `10.232.0.0/22`.)*
- **API Endpoint**: `https://cl02tl-api.alexlebens.dev:6443` (DNS A records pointing to the 3 `cl02tl` control-plane IPs via `external-dns`).
- **Pod & Service CIDRs**: Non-overlapping with `cl01tl` (e.g., Pod CIDR `10.245.0.0/16`, Service CIDR `10.97.0.0/12`).
- **LoadBalancer Pool / BGP**: Separate `/29` allocation (e.g., `10.234.0.40`–`10.234.0.47`) with a dedicated BGP peer group on the UDM-Pro (or Cilium L2 announcements).

### Inter-Cluster Security Model

1. **Least-Privilege Auth & TLS**:
    - **OpenBao (`cl02tl` → `cl01tl`)**: Dedicated Kubernetes auth mount (`auth/k8s-cl02tl`) with a scoped policy permitting read-only access strictly to `kv/cl02tl/*` over HTTPS (`https://openbao.alexlebens.dev`).
    - **ArgoCD (`cl01tl` → `cl02tl`)**: TLS to `cl02tl-api.alexlebens.dev:6443` authenticated by a dedicated `argocd-manager` ServiceAccount token stored in OpenBao.
    - **Harbor, S3 & External DBs**: Enforce HTTPS / `sslmode=verify-full` with per-app credentials scoped to `cl02tl`.
2. **UDM-Pro Inter-VLAN Allow-List** *(when using a dedicated `cl02tl` VLAN)*:
    - Allow `cl01tl` → `cl02tl`: TCP `6443` (ArgoCD → `cl02tl` API) and Prometheus scrape ports if needed.
    - Allow `cl02tl` → `cl01tl`: TCP `443` (internal Gateway for OpenBao, Harbor, Garage S3, Blackbox probes) plus any explicitly exposed DB ports.
    - Default-deny all other inter-VLAN traffic between `cl01tl` and `cl02tl`.
3. **Optional Cilium WireGuard / ClusterMesh**:
    - Enable Cilium transparent WireGuard encryption (`encryption.type: wireguard`) for encrypted node-to-node traffic; reserve Cilium ClusterMesh only if direct cross-cluster `ClusterIP` service discovery is needed later.

### Day-0 Bootstrap Sequence

1. **Generate & Apply Talos Configs**:
    - Generate `cl02tl` secrets and configs via `CLUSTER=cl02tl mise run config:gen`.
    - Apply `rpi-controlplane` to the 3 control-plane Pis and `rpi-worker` to the 2 worker Pis (`talosctl apply-config --insecure`).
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

## 4. Deploying Talos Image Updates to the TFTP Server

Because `cl02tl` boots Talos directly from TFTP into RAM, OS upgrades do **not** run `talosctl upgrade` against SD cards — instead, you stage the new kernel + initramfs on the TFTP server and perform a rolling reboot.

### Versioned TFTP Directory Layout

Keep versioned subdirectories under `/tftpboot/talos/` and point the active boot files via symlinks (or atomic copy if the TFTP daemon chroots symlinks) so rollbacks are instant:

```text
/tftpboot/
├── start4.elf
├── fixup4.dat
├── bcm2711-rpi-4-b.dtb
├── overlays/
├── config.txt
├── cmdline.txt
├── vmlinuz-arm64 -> talos/v1.14.6/vmlinuz-arm64
├── initramfs-arm64.xz -> talos/v1.14.6/initramfs-arm64.xz
└── talos/
    ├── v1.14.6/
    │   ├── vmlinuz-arm64
    │   └── initramfs-arm64.xz
    └── v1.15.0/
        ├── vmlinuz-arm64
        └── initramfs-arm64.xz
```

### Upgrade Procedure

1. **Bump Version in `talos-config`**:
    - Update `talos_version` (and `schematic` ID if extensions changed) in `talos-config/clusters/cl02tl/cluster.yaml`, then run `CLUSTER=cl02tl mise run check`.
2. **Stage New Images on the TFTP Server**:
    - Download the matching `arm64` kernel and initramfs from Talos Image Factory (can be wrapped in a `mise run tftp:sync` task):

```bash
SCHEMATIC="070e27760c2adc547b8942693b3465d10f6b5b3333df5406fafd969ccc0c6d9f"
VERSION="v1.15.0"
TFTP_DIR="/tftpboot/talos/${VERSION}"

mkdir -p "${TFTP_DIR}"
curl -fL "https://factory.talos.dev/image/${SCHEMATIC}/${VERSION}/kernel-arm64" \
  -o "${TFTP_DIR}/vmlinuz-arm64"
curl -fL "https://factory.talos.dev/image/${SCHEMATIC}/${VERSION}/initramfs-arm64.xz" \
  -o "${TFTP_DIR}/initramfs-arm64.xz"

# Atomically switch active boot targets (use cp -f if TFTP server disallows symlinks)
ln -sfn "talos/${VERSION}/vmlinuz-arm64" /tftpboot/vmlinuz-arm64
ln -sfn "talos/${VERSION}/initramfs-arm64.xz" /tftpboot/initramfs-arm64.xz
```

3. **Canary & Rolling Reboot**:
    - Reboot **one worker node first** (`CLUSTER=cl02tl mise run node:reboot <worker-1>`) and verify it boots the new version (`CLUSTER=cl02tl mise run node:list`) and returns `Ready`.
    - Reboot the **3 control planes one at a time** (waiting for `etcd` quorum and `node:health` between each), followed by the remaining worker.
    - Never reboot more than one control-plane Pi concurrently.
4. **Kubernetes Upgrade (If Bumped)**:
    - After all 5 nodes are on the new Talos version, run `CLUSTER=cl02tl mise run cluster:upgrade-k8s` (dry-run), then `--apply`.
5. **Instant Rollback**:
    - If a canary node fails to boot or misbehaves on the new Talos release, flip the symlinks (or copy files) back to the previous `/tftpboot/talos/<prev-version>/` directory and power-cycle/reboot that node — no SD-card reflashing required.

---

## 5. Candidate Workloads to Offload from `cl01tl`

### Tier 1: Zero-PVC Stateless Workloads (Immediate Drop-In Moves)

Audited from live `cl01tl` Deployments with **zero PVCs** (all ARM64-compatible, minimal disk writes):

| Category                        | Workloads                                                                                                  | Benefit                                                     |
| :------------------------------ | :--------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------- |
| **Out-of-Band Monitoring**      | `blackbox`, `unpoller`, `synology-snmp`, `speedtest-exporter`, `s3-exporter`, `shelly-plug`, `version-checker` | Continues probing and monitoring `cl01tl` during outages    |
| **Network, Relay & Ops**        | `cloudflare-ddns`, `postfix`, `headlamp`, `garage-a` *(UI for `ps02sn`)*                                   | Keeps DDNS, mail alerts, and K8s UI up during `cl01tl` maintenance |
| **Static Sites & Dashboards**   | `homepage`, `docs`, `blog`, `web-assets`                                                                   | Pure static/stateless frontends                             |
| **Stateless Web Utilities**     | `bentopdf`, `element-web`, `excalidraw`, `isponsorblocktv`, `omni-tools`, `whodb`                          | Frees pod slots on `cl01tl` with zero storage dependency    |

### Tier 2: Optional Stateless Frontends Backed by `cl01tl` DB / S3

Pure web frontends whose state lives entirely in PostgreSQL or S3 on `cl01tl` (zero SD-card writes on `cl02tl`, though they depend on `cl01tl` for database access):

- `donetick`, `freshrss`, `kaneo`, `memos`, `pipedash`, `reactive-resume`, `sparkyfitness`, `thingport`, `yamtrack`

### Keep on `cl01tl` (5× Intel NUCs)

- **AI / ML / Intel iGPU**: `llama-server`, `pocket-tts`, `immich`, `frigate`, `jellyfin`, `plex`, `tdarr`, `librechat`
- **Stateful Storage, DBs & Observability**: `rook-ceph`, `garage-b`, `harbor`, `loki`, `thanos`, `kube-prometheus-stack`, `elastic-operator`, `blocky`+PowerDNS, `home-assistant`, `vaultwarden`, `paperless-ngx`, `affine`, `outline`, `tubearchivist`, `languagetool`, `open-archiver`
- **CI & Media Pipeline**: `gitea` (`buildx-runner` + runners), `qbittorrent`, `slskd`, `sonarr*`, `radarr*`, `lidarr`, `bazarr`, `prowlarr`, `unpackerr`, `posterizarr`, `n8n`
