---
title: cl02tl Platform Rollout & ps08rp/ps09rp Subsumption
description: Phased implementation plan for building out cl02tl platform services, cross-cluster secrets/observability, migrating ps08rp/ps09rp services, and subsuming both Raspberry Pis into cl02tl as workers
icon: material/layers-triple
status: archived
completed: 2026-12-27
---

<h1 align="center">cl02tl Platform Rollout &amp; ps08rp/ps09rp Subsumption</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Incremental roadmap from the live 3-node <code>cl02tl</code> control plane to full platform parity, cross-cluster observability/secrets, out-of-band service migration, and subsuming <code>ps08rp</code>/<code>ps09rp</code> as workers.</figcaption>
</figure>

</br>

## Overview

- **Related Plans:** [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md) · [Multi-Cluster CI, GitOps & Cross-Repo Automation](multi-cluster-ci-gitops.md)

`cl02tl` is online with a 3-node Raspberry Pi 4 control plane managed by `cl01tl`'s ArgoCD hub. This plan breaks the remaining build-out into independent, bite-sized chunks so each phase can be completed and merged on its own.

### Completed Day-0 Baseline

| Component                                 | State                                                                                                                                                                                                                  |
| :---------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Control Plane Nodes**                   | `talos-cm7-qxj` (`10.238.0.11`, `e4:5f:01:5e:de:fc`), `talos-vn5-68c` (`10.238.0.12`, `e4:5f:01:5e:a3:32`), `talos-lwc-dyj` (`10.238.0.13`, `e4:5f:01:5e:df:ce`)                                                       |
| **Worker Nodes**                          | `talos-itp-e01` (`10.238.0.21`, ex-`ps09rp`, USB mic / `mediamtx`), `talos-3tr-xue` (`10.238.0.22`, ex-`ps08rp`, Eaton UPS / `nut-server`)                                                                             |
| **Versions**                              | Talos `v1.14.8` (`arm64`), Kubernetes `v1.37.4`, 3-member `etcd` quorum                                                                                                                                                |
| **DNS & Endpoint**                        | `https://cl02tl-api.alexlebens.dev:6443` (`external-dns` A records on `cl01tl` `cluster-service-records`)                                                                                                              |
| **Core Charts (`clusters/cl02tl/helm/`)** | `cilium` `1.20.6` (`cluster.id: 2`, `10.245.0.0/16`, BGP ASN `64514`, LB pool `10.237.0.30–.39`, `devices: end0 enabcm6e4ei0`), `coredns` `1.50.10` (`10.112.0.10`), `argocd-manager`, `talos` (`agent-readonly` RBAC) |
| **Hub-Spoke GitOps**                      | `cluster-cl02tl` Secret synced from OpenBao `secret/cl01tl/argocd/clusters/cl02tl`; `cl02tl-cilium`, `cl02tl-coredns`, and `application-set-cl02tl` registered in `cl01tl` `stack`                                     |
| **Dev/CI Access**                         | `reader@cl02tl` (`os:reader`) in dev container `talosconfig`; `agent-readonly@cl02tl` kubeconfig & `KUBECONFIG_CL02TL` secret                                                                                          |

> [!NOTE]
> Kargo manages both `cl01tl` and `cl02tl` automatically (all `clusters/cl02tl/helm/**` charts have live `Stage`s in the `cl02tl` Kargo project). `render-manifests.yaml` is only needed manually if bypassing Kargo.

```mermaid
flowchart LR
    P1["Phase 1<br/>Core Platform"] --> P2["Phase 2<br/>Secrets, Metrics &amp; Logs"]
    P2 --> P3["Phase 3<br/>ps08rp/ps09rp Services<br/>&amp; Stateless Offload"]
    P3 --> P4["Phase 4<br/>Subsume ps08rp &amp; ps09rp<br/>as cl02tl Workers"]
```

---

## Phase 1 — Core Platform Services

Work through these in order; each is a standalone Helm chart under `clusters/cl02tl/helm/`:

1. **UDM-Pro BGP Peering (manual on UDM-Pro):** ✅
    - Add FRR BGP neighbor config for `cl02tl` (`ASN 64514`, peers `10.238.0.11`–`.13`, router peer `ASN 64512`) so `10.237.0.30–10.237.0.39` LoadBalancer IPs route across VLANs. _(Verify peering state from host with `kubectl --context=admin@cl02tl get ciliumbgpnodeconfigs`.)_
2. **`metrics-server`** ✅ (`kube-system`, `cl02tl-metrics-server` in `cl01tl` `stack`, excluded from `application-set-cl02tl`):
    - `Synced`/`Healthy`; `kubectl top nodes` working.
3. **`external-secrets`** ✅ (Phase 2 OpenBao `auth/k8s-cl02tl` setup complete):
    - `Synced`/`Healthy`; `ClusterSecretStore/openbao` is `Valid` (`https://bao.alexlebens.dev`), and `cert-manager/cloudflare-api-token` is `SecretSynced`.
4. **`cert-manager`** ✅:
    - `Synced`/`Healthy`; `ClusterIssuer/letsencrypt-issuer` is `ACMEAccountRegistered`, and `traefik/websecure-dev-gateway-cert` is `Ready`.
5. **Ingress (`traefik` + `gateway-api`)** ✅:
    - Both `cl02tl-gateway-api` and `cl02tl-traefik` are `Synced`/`Healthy`; `Gateway/traefik-gateway` is `Programmed: True` at `10.237.0.30`.
    - _(Note: `cilium.gatewayAPI.enabled` stays `false` on `cl02tl` due to Envoy upstream connection timeouts seen on `cl01tl`.)_
6. **`external-dns`** ✅ _(deployed in Phase 3)_:
    - Configured in Phase 3 alongside `blocky`/PowerDNS with **`txtOwnerId: cl02tl`** (keeping `cl02tl`, `cl02tl-api`, `cl02tl-endpoint`, and `talos-*` owned by `cl01tl`).
7. **`reloader`** ✅:
    - `Synced`/`Healthy` (`reloader` running).

---

## Phase 2 — Cross-Cluster Secrets, Metrics & Logs

Keep `cl02tl` SD-card writes minimal — **no local TSDB, Loki, or databases**.

- **Secrets (`cl02tl` → `cl01tl` OpenBao)** ✅:
    - Dedicated Kubernetes auth mount (`auth/k8s-cl02tl`) configured in `cl01tl`'s OpenBao with read-only policy for `secret/data/cl02tl/*` (and explicitly shared ACME/DNS keys).
    - `external-secrets` deployed on `cl02tl` with `ClusterSecretStore/openbao` (`Valid`) over HTTPS (`https://bao.alexlebens.dev`).
- **Metrics & Logs (agent-only)** ✅:
    - `clusters/cl02tl/helm/alloy` (DaemonSet using built-in `prometheus.exporter.unix`, cAdvisor via `alloy-node-metrics` RBAC, `kube-state-metrics` scrape, and `prometheus.operator.{servicemonitors,podmonitors,probes}` discovery) + `clusters/cl02tl/helm/kube-state-metrics` + `clusters/cl02tl/helm/prometheus-operator-crds`.
    - `remote_write` metrics with `cluster="cl02tl"` to `https://prometheus-write.alexlebens.dev/api/v1/receive` (`thanos-receive` in `cl01tl`'s `thanos` chart, preserving `cluster="cl02tl"` natively without Thanos Sidecar label collisions).
    - Push pod logs with `cluster="cl02tl"` to `https://loki.alexlebens.dev/loki/api/v1/push`.

---

## Phase 3 — `ps08rp` / `ps09rp` Service Migration & Stateless Offload

Move non-hardware-bound services onto `cl02tl` before touching the physical `ps08rp`/`ps09rp` hosts:

### First Group (Priority)

1. **`blackbox-exporter`** ✅: Stateless 2-replica prober exposed on BGP LoadBalancer IP `10.237.0.34:9115` (`blackbox-cl02tl.alexlebens.dev`), syncing `blackbox.yaml` from OpenBao `/cl02tl/blackbox/config`. `cl01tl`'s local `blackbox` is exposed on `10.234.0.36:9115` (`blackbox-cl01tl.alexlebens.dev`) for cross-cluster probing. `common-helpers` `3.0.0` adds `global.cluster` automatic internal/external prober flipping (`3.1.0` drops `ps08rp`/`ps09rp`); `cl02tl` `headlamp`/`traefik` probes are wired, `ps08rp`/`ps09rp` probers and retired service targets are removed from `cl01tl`, and `hosts/ps08rp/blackbox-exporter` + `hosts/ps09rp/blackbox-exporter` are removed.
2. **`chrony` (NTP)** ✅: Stateless 2-replica `chronyd -x` NTP/NTS server (`123/udp`, `4460/tcp`, shared `ntskeys` from OpenBao `/cl02tl/chrony/ntskeys` with `ntsrotate 0`) exposed on BGP LoadBalancer IP `10.237.0.31` with `Certificate/chrony-tls` (`ntp.alexlebens.dev`, `ntp-cl02tl.alexlebens.dev`) via `cert-manager`. Runs non-root (`NET_BIND_SERVICE` only, no `CAP_SYS_TIME`). Talos `TimeSyncConfig` live on `ntp.alexlebens.dev` + `time.cloudflare.com` (NTS), and UniFi global NTP (`unifi_setting_ntp` in `tofu/unifi`) is configured with `10.237.0.31` plus Cloudflare/Google IPv4 fallbacks (`162.159.200.1`, `162.159.200.123`, `216.239.35.0`).
3. **`blocky` / PowerDNS (DNS) + `external-dns`** ✅: `cl02tl` Blocky (2 replicas, `10.237.0.32`: `53`, `853`, `443`) + ephemeral in-RAM `gsqlite3` PowerDNS (`10.237.0.33`: `8081` API). `cl01tl` PowerDNS API exposed at `10.234.0.34:8081`. `cl02tl` `external-dns` (`txtOwnerId: cl02tl`) and `cl01tl` `external-dns` sync to `cl01tl`, `cl02tl`, and UniFi (`external-dns-pdns-ps08rp`/`ps09rp` and `powerdns-http` scrape targets removed). UniFi DHCP DNS (`10.234.0.32`, `10.237.0.32` across both `lan_networks` and cluster `networks`), Talos `ResolverConfig` (`10.234.0.32`, `10.237.0.32`, `192.168.1.1`), and `dns-common-names` (`dns1` → `blocky`, `dns2` → `blocky-cl02tl`) are live.
4. **`headlamp`** ✅: Stateless, lightweight out-of-band Kubernetes UI if `cl01tl` ingress is down.
    - Deployed standalone per cluster (`inCluster: true`) at `cl02tl.headlamp.alexlebens.dev` (`cl02tl`) and `headlamp.alexlebens.dev` + `cl01tl.headlamp.alexlebens.dev` (`cl01tl`). Both clusters expose `web-headlamp` / `websecure-headlamp` (`*.headlamp.alexlebens.dev`) listeners on `traefik-gateway` to provision `websecure-dev-headlamp-gateway-cert` via Cloudflare DNS-01.
    - Generic `Kubernetes (cl02tl)` Pocket ID client (`62251E43-9B83-47FA-B069-A060B00CC382`) registered in `cl01tl`'s `pocket-id-operator`, backed by OpenBao `/cl02tl/pocket-id/oidc/kubernetes`, with a `headlamp-admin` ServiceAccount for break-glass token login. `cl02tl` internal/external probes are wired via `common-helpers` (`global.cluster: cl02tl`).
5. **`openbao` _(transit auto-unseal + out-of-band secrets)_** ✅: 3-node HA Raft cluster on `cl02tl` (`https://cl02tl.bao.alexlebens.dev` via `web-bao` / `websecure-bao` Gateway listeners and `BackendTLSPolicy` TLS 1.3), backed by 3 static `hostPath` `PersistentVolume`s (`/var/openbao`, `openbao-local`, 1-per-control-plane node) with a `fix-permissions` initContainer, Pocket ID OIDC SSO (`openbao-cl02tl`), Homepage link, and manual Shamir unseal (keys kept offline). Daily Raft snapshots (`15 4 * * *`) target a dedicated Tier A bucket (`openbao-cl02tl-backups`). `cl01tl` OpenBao configured for `seal "transit"` (`transit/autounseal-cl01tl` via static `openbao-transit-token` Secret) with `vault-unseal` deployments retired.

### Optional / Lightweight Additions

- **Added:**
    - `cloudflare-ddns` ✅ _(moved from `cl01tl` to `cl02tl`; seed `/cl02tl/cloudflare-ddns`, `/cl02tl/ntfy/users/cl02tl`, and `/cl02tl/ntfy/topics` in OpenBao before syncing)_
    - `kubelet-serving-cert-approver` ✅ _(deployed on `cl02tl`; `rotate-server-certificates: "true"` enabled in shared Talos `common.yaml`, serving CSRs approved on `cl01tl` and `cl02tl`, and `--kubelet-insecure-tls` / `insecure_skip_verify = true` removed from `metrics-server` and `alloy`)_
- **Planned (One Step per Git Commit):**
    1. **`version-checker`** ✅ (`clusters/cl02tl/helm/version-checker`): Deployed `version-checker` on `cl02tl` with `ServiceAccount` + read-only `ClusterRole` (`pods`), Docker Hub & GHCR `ExternalSecret`s from OpenBao (`/cl02tl/version-checker/dockerhub`, `/cl02tl/version-checker/ghcr`), and `ServiceMonitor` scraped by `cl02tl` `alloy` (remote-written with `cluster="cl02tl"`). _(Note: `cl01tl`'s `version-checker` `PrometheusRule`s currently evaluate only `cl01tl`'s local Prometheus TSDB, and its Grafana dashboard does not yet expose a `$cluster` variable filter.)_
    2. **`tailscale-operator` + `blocky` Tailscale endpoint** ✅ (`clusters/cl02tl/helm/tailscale-operator` + `clusters/cl02tl/helm/blocky`): Deployed a minimal `tailscale-operator` (`hostname: tailscale-operator-cl02tl`, `operator-oauth` `ExternalSecret` from OpenBao `/cl02tl/tailscale/credentials/k8s-operator`, `ProxyClass/default`, 2-replica `Connector/subnet-router-local` with `subnet-router-local-cl02tl-` advertising 8 LAN/VLAN/LB routes for cross-cluster HA failover, no `DNSConfig`), and annotated `cl02tl` `blocky-dns-external` (`tailscale.com/expose: "true"`, `tailscale.com/hostname: blocky-cl02tl`) to expose `cl02tl` Blocky as a secondary DNS endpoint on the tailnet.
    3. **`talos` `etcd` defrag & snapshot jobs** ✅ (`clusters/cl02tl/helm/talos`): Extended the existing `cl02tl` `talos` chart with:
        - **`etcd-defrag`**: Staggered weekly `talosctl etcd defrag` CronJobs across `talos-cm7-qxj` (`10 1 * * 0`), `talos-vn5-68c` (`20 1 * * 0`), and `talos-lwc-dyj` (`30 1 * * 0`), mounting `talosconfig` via `ExternalSecret` from OpenBao (`/cl02tl/talos/talosconfig`).
        - **`etcd-backup` (snapshots)**: Daily `talos-backup` + `s3-prune` CronJobs (`S3_PREFIX: "cl02tl/etcd"`, `CLUSTER_NAME: "cl02tl"`, staggered `30 2`, `30 3`, `30 4`) targeting the existing S3 backup tiers (`a-ps02sn`, `c-ps10rp`, `d-cs01bb`) with `talos-backup-secrets` (`os:etcd:backup`) and `ExternalSecret`s reusing `/s3/{a,c,d}/keys/talos-backups` + `/s3/{a,c,d}/config`, plus `/cl02tl/talos/etcd-backup` and `ntfy` (`https://ntfy.alexlebens.dev`).
- **Defer / skip for now:** `descheduler` (revisit once `ps08rp`/`ps09rp` join as workers), `eraser` (low image churn on `cl02tl`).

### Hardware-Bound / Second Group (Plan with Phase 4)

- **`talos`**: `agent-readonly` RBAC and `etcd` defrag/snapshot CronJobs deployed (`cl02tl-talos`).
- **`nut-server`**: USB-attached to the Eaton UPS (`0463:ffff`) on `ps08rp` — moving to `cl02tl` via `generic-device-plugin` in Phase 4.
- **`mediamtx`**: USB mic (`A28`, ALSA `/dev/snd`) on `ps09rp` — stock Talos `v1.14.8` (`6.18.67-talos`) does not ship `/lib/modules/6.18.67-talos/kernel/sound`, so `siderolabs/usb-audio-drivers` is added to the ARM64 RPi schematic (`8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889`) with `snd-usb-audio` in `machine.kernel.modules`; moving to `cl02tl` via `generic-device-plugin` in Phase 4.

### Additional Tier 1 Offload Candidates

See [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md#5-candidate-workloads-to-offload-from-cl01tl) (`unpoller`, `synology-snmp`, `homepage`, `docs`, `blog`, etc.).

---

## Phase 4 — Subsuming `ps08rp` & `ps09rp` as `cl02tl` Workers

Both hosts are Raspberry Pi 4 (8 GB) nodes that can become `cl02tl`'s 2 workers (`rpi-worker` profile in `clusters/cl02tl/talos/cluster.yaml`, `10.238.0.21` and `10.238.0.22`).

### Pre-Migration Blockers

1. **Hardware-Bound Services:**
    - **`ps08rp`** runs **`nut-server`** (USB connection to the Eaton UPS `0463:ffff`). Migrate to `cl02tl` with `generic-device-plugin` before wiping `ps08rp`.
    - **`ps09rp`** runs **`mediamtx`** (USB mic `A28`, ALSA `/dev/snd`). Stock Talos `v1.14.8` (`6.18.67-talos`) omits `/lib/modules/6.18.67-talos/kernel/sound`, so the `siderolabs/usb-audio-drivers` Image Factory extension (`8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889`) and `snd-usb-audio` module config are required; migrate to `cl02tl` with `generic-device-plugin` before wiping `ps09rp`.
2. **DNS & NTP Bootstrap Loop:**
    - Talos `ResolverConfig` (`10.234.0.32`, `10.237.0.32`, `192.168.1.1`) and `TimeSyncConfig` (`ntp.alexlebens.dev`, `time.cloudflare.com` with NTS) are wired up so neither cluster depends solely on itself or `ps08rp`/`ps09rp` to boot.
    - `blackbox-exporter` has been removed from `hosts/ps08rp` and `hosts/ps09rp`; `blocky` and `chrony` are waiting on 24h DHCP lease rollover verification before removal.
3. **DNS & Config Renames:**
    - UniFi DHCP `dhcp_dns` (`infrastructure/tofu/unifi/locals.tf`), UniFi global NTP (`unifi_setting_ntp`), Talos `ResolverConfig` / `TimeSyncConfig` (`infrastructure/talos/patches/common.yaml`), and `dns-common-names` are live, and `ps08rp`/`ps09rp` have been removed from `common-helpers` (`3.1.0`, rolled out across 100% of `cl01tl`/`cl02tl` charts), `blackbox`, `tailscale-operator`, `external-dns`, and `kube-prometheus-stack` `powerdns-http`.

### Planned Steps (One Step per Git Commit)

1. **Remove retired `blocky` & `chrony` from `hosts/ps08rp` & `hosts/ps09rp`**: ✅ Removed with the full `hosts/ps08rp` and `hosts/ps09rp` directories in step 5.
2. **Add USB hardware support on `cl02tl` (`siderolabs/usb-audio-drivers`, `node-feature-discovery`, `generic-device-plugin`)**: ✅ Updated `hosts/ps02sn/pxe/schematics/arm64.yaml` (`8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889` with `siderolabs/usb-audio-drivers`) and added `snd-usb-audio` in `clusters/cl02tl/talos/patches/common.yaml`, deployed `clusters/cl02tl/helm/node-feature-discovery` (ARM64 USB class `01`/`03` + `eaton-ups` / `usb-audio` custom rules), and deployed `clusters/cl02tl/helm/generic-device-plugin` (`devic.es/eaton-ups` for `0463:ffff`, `devic.es/capture` for `/dev/snd/controlC{0..3}` + `pcmC{0..3}D0c`). _(Upgrade `cl02tl` nodes to the new schematic, apply machine config, and revisit Kubernetes DRA `resource.k8s.io/v1` once USB DRA drivers mature.)_
3. **Migrate `nut-server` to `cl02tl` (`10.237.0.35`)**: ✅ Live on `talos-3tr-xue` (`2/2 Running`). Deployed `clusters/cl02tl/helm/nut-server` (`nut-upsd` + `nut-exporter` `ServiceMonitor` relabeled to `job="nut-exporter"`, `ExternalSecret/nut-server-users` from OpenBao `/cl02tl/nut-server/users` including `API_PASSWORD`, `/run` `emptyDir`, `tailscale.com/expose: "true"` as `nut-cl02tl`, `Recreate` strategy, NFD `eaton.feature.node.kubernetes.io/ups: "true"` selector + `devic.es/eaton-ups` claim). Synology DSM (`ps02sn`), Talos `nut.sops.yaml`, and `cl01tl` `blackbox` (`cl02tl-nut-server`) are cut over, and `cl01tl`'s `nut-exporter-http` `ScrapeConfig` is removed.
4. **Migrate `mediamtx` to `cl02tl` (`10.237.0.36`)**: ✅ Live on `talos-itp-e01` (`1/1 Running`). Deployed `clusters/cl02tl/helm/mediamtx` (FFmpeg + RNNoise pipeline, `MTX_METRICS=yes` `ServiceMonitor`, `Recreate` strategy, NFD `usb.feature.node.kubernetes.io/audio: "true"` selector + `devic.es/capture` claim). `cl01tl` `frigate` (`rtsp://mediamtx.alexlebens.dev:8554/mic`) and `blackbox` (`cl02tl-mediamtx`) are cut over.
5. **Subsume `ps09rp` → `ps08rp` as `cl02tl` workers & remove host leftovers**: ✅ `talos-itp-e01` (`10.238.0.21`) and `talos-3tr-xue` (`10.238.0.22`) are live in `cl02tl` (`4` CPUs, `~7.6 GiB` RAM each), added to `clusters/cl02tl/talos/cluster.yaml`, and added to `external-dns` (`cl02tl-endpoint` + individual A records). Old `ps08rp`/`ps09rp` scrapes (`kube-prometheus-stack`), probes (`blackbox`), static `DNSEndpoint`s (`external-dns`), `hosts/ps08rp/`, `hosts/ps09rp/`, Komodo Periphery workflow jobs, `README.md` entries, and `docs/Applications/{ps08rp,ps09rp}` pages are all removed.

### Cutover Steps (One Pi at a Time)

1. Update RPi 4 EEPROM (`BOOT_ORDER=0xf21`, `TFTP_PREFIX=0`) and record wired MAC.
2. Move switch port to VLAN 5 (`cl02tl`), set static DHCP reservation (`10.238.0.21` / `.22`).
3. Zero the first 16 MB of the SD card (`sudo dd if=/dev/zero of=/dev/rdiskN bs=1m count=16`) before inserting.
4. PXE boot into Talos maintenance mode, apply `rpi-worker` config (`talosctl apply-config --insecure`).
5. Verify node joins `cl02tl` as `Ready`, uncomment in `clusters/cl02tl/talos/cluster.yaml`, and add its `external-dns` A record.

---

## Day-0 Lessons Learned

> [!NOTE]
> Permanent homes for these lessons learned: [PXE Boot & Recovery (ps02sn)](../Configuration/pxe-boot.md), [USB Device Passthrough (cl02tl)](../Configuration/usb-device-passthrough.md), and [Talos (`cl01tl`)](../../Applications/cl01tl/talos.md).

Recorded from the initial `cl02tl` control-plane bootstrap so worker onboarding goes smoothly:

- **UniFi TFTP Option 66:** `filipowm/unifi` v1.1.0 manages `dhcpd_boot_server` / `dhcpd_boot_filename`, but not UniFi's separate **TFTP Server (Option 66)** field — set it manually to `10.232.1.61` on dedicated cluster VLANs.
- **Factory-Formatted SD Cards (`wipe: false`):** Brand-new 64 GB SD cards ship with exFAT/FAT32 partitions. Zero the first 16 MB before PXE booting with `wipe: false`, or Talos will hang mid-install.
- **Non-Deterministic MMC Naming:** RPi 4 can probe the SD card as `/dev/mmcblk0` or `/dev/mmcblk1`. `clusters/cl02tl/talos/patches/common.yaml` now uses `disk.transport == "mmc"`.
- **NIC Naming (`end0` vs `enabcm6e4ei0`):** Some RPi 4 boards expose the Ethernet controller via Device Tree (`end0`) and others via ACPI (`enabcm6e4ei0`). `clusters/cl02tl/helm/cilium/values.yaml` lists `devices: end0 enabcm6e4ei0` so Cilium auto-selects per node.
- **EDK2/ACPI Fallback (`1` CPU / `~2.8 GiB` RAM) & `sd-boot` vs GRUB Upgrade Failure (`siderolabs/talos#14799`):** On Day-0 install, `pftf/RPi4` EDK2 (`RPI_EFI.fd`) booted in UEFI mode so Talos `NewAuto()` installed `sd-boot` instead of GRUB (and could fall back to ACPI with `1` CPU / `2917512Ki` RAM). Once booted natively under RPi 4 U-Boot (where `efivarfs` is read-only), `talosctl upgrade` fails with `failed to create efivarfs reader/writer: invalid argument` — upstream confirmed `sd-boot` is unsupported on SBCs. Direct `start4.elf` TFTP also hits a 16-bit block counter limit (~91.7 MiB max) on Talos's `141 MB` `initramfs.xz`, so `hosts/ps02sn/pxe/` now boots `u-boot.bin` + `pxelinux.cfg/default` + decompressed ARM64 `Image` (`booti`) in non-UEFI Device Tree mode so future PXE-installed workers (`ps08rp`, `ps09rp`) install **GRUB**. All 3 `cl02tl` control planes (`talos-cm7-qxj`, `talos-vn5-68c`, `talos-lwc-dyj`) are now migrated to GRUB + `siderolabs/usb-audio-drivers` via U-Boot PXE. After onboarding or rebooting any RPi 4 node, verify `kubectl --context=agent-readonly@cl02tl get nodes -o custom-columns=NAME:.metadata.name,CPU:.status.capacity.cpu,MEM:.status.capacity.memory` shows `4` CPUs and `~7.6 GiB` RAM.
- **Wildcard DNS + `ndots:5`:** Having `alexlebens.dev` in node `/etc/resolv.conf` search domains causes Kubernetes pods to resolve `cl02tl-api.alexlebens.dev` as `cl02tl-api.alexlebens.dev.alexlebens.dev` (matching the `*.alexlebens.dev` wildcard). Ensure `searchDomains.disableDefault: true` is applied to `cl01tl` nodes.
