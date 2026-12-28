---
title: Talos Platform Roadmap & Medea OS
description: Decision record for staying on Talos Linux, why the Fedora CoreOS migration was dropped, and the conditions for a future move to Medea OS
icon: material/map-marker-path
---

<h1 align="center">Talos Platform Roadmap &amp; Medea OS</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Stay on Talos Linux for <code>cl01tl</code> and <code>cl02tl</code>, and track <a href="https://medea.systems/">Medea OS</a> as the long-term exit path if Talos becomes unsuitable for homelab use.</figcaption>
</figure>

</br>

## Overview & Decision

- **Tracking:** [INF-123](https://kaneo.alexlebens.dev/homelab/task/INF-123/migrate-cl01tl-and-cl02tl-from-talos-linux-to-fedora-coreos) (Kaneo; originally the Fedora CoreOS migration, now re-scoped to this roadmap)
- **Related Plans:** [Talos Multi-Cluster Architecture](talos-multi-cluster.md) · [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md) · [Critical Service High Availability](worker-node-ha.md)

The previous plan moved the homelab to new Fedora CoreOS clusters (`cl02fd` and `cl03fd`) because of uncertainty over the future of Talos Linux after the Sidero Labs acquisition. That plan is **withdrawn**:

- **Stay on Talos Linux** for now. `cl01tl` is **not** rebuilt, and the clusters keep the `tl` suffix.
- A community effort ([Medea](https://medea.systems/)) has formed around a soft fork of Talos for homelabs, with a stated plan to hard fork if that becomes necessary. This removes the urgency of leaving Talos and keeps the existing API-driven, immutable, GitOps-friendly model.
- **PXE is kept for install and recovery on both clusters.** Nodes are installed to disk and boot from disk first, so PXE is only used to install, rebuild or recover a node (no USB media or KVM), and the PXE image is kept at the cluster version.
- **PXE boot work carried over.** The out-of-band PXE work (`dnsmasq` + static HTTP on `ps02sn`, UniFi network boot) is OS-agnostic and carries over to Talos. See [cl02tl Raspberry Pi PXE Boot & Stateless Offload](cl02tl-rpi-pxe-boot.md).
- **Medea OS is the planned future OS**, adopted only if the criteria below are met.

| Cluster  | Hardware                                                              | Arch    | OS                                | Role                                            |
| :------- | :-------------------------------------------------------------------- | :------ | :-------------------------------- | :---------------------------------------------- |
| `cl01tl` | 5× Intel NUC (3 control planes + 2 workers; 2 NUCs not yet installed) | `amd64` | Talos Linux (installed to disk)   | Production; **ArgoCD hub**                      |
| `cl02tl` | 5× Raspberry Pi 4 (3 control planes + 2 workers)                      | `arm64` | Talos Linux (installed to SD/USB) | Stateless / out-of-band workloads; ArgoCD spoke |

## What Is Retained from the Fedora CoreOS Plan

| Item                                                                                                 | Status on Talos                                                                                                                                                                                                             |
| :--------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Out-of-band PXE stack on `ps02sn`                                                                    | **Kept**, simplified: `dnsmasq` + Caddy static HTTP in `hosts/ps02sn/pxe/` replaces Matchbox (Talos needs no Ignition; nodes boot into maintenance mode and receive config manually via `talosctl apply-config --insecure`) |
| Pi 4 EDK2 UEFI firmware + `ipxe-arm64.efi` + `autoexec.ipxe`                                         | **Kept** (already staged on `ps02sn`)                                                                                                                                                                                       |
| Per-cluster UniFi networks via `tofu/unifi/` (`cl01tl` VLAN 4, `cl02tl` VLAN 5, and `cl03tl` VLAN 6) | **Kept**, renamed `cl01tl` / `cl02tl` / `cl03tl`                                                                                                                                                                            |
| Multi-cluster network plan (unique pod CIDR, Cilium cluster id, BGP ASN, LB pool)                    | **Kept**, renamed `cl02tl`                                                                                                                                                                                                  |
| Hub-and-spoke ArgoCD                                                                                 | **Kept**; the hub stays on `cl01tl` (no `cl03` cluster)                                                                                                                                                                     |
| `cl03fd`, `cl04fd`, TopoLVM, Rook-Ceph relocation, staged app cutover                                | **Dropped**                                                                                                                                                                                                                 |
| Butane/Ignition, K3s, SOPS render pipeline, Zincati, `os/fcos-base/`, `fcos:render`, `check:fcos`    | **Dropped**; Talos machine configs from `talos-config` replace them                                                                                                                                                         |

## Suffix & Naming Policy

- Clusters keep the **`tl`** suffix (`cl01tl`, `cl02tl`). The `fd` suffix is retired.
- If Medea OS supports an **in-place upgrade** of an existing Talos node, the clusters keep their names and identities across the switch.
- If it only supports a rebuild, decide then whether to rename (for example, a new suffix for the Medea OS cluster) when a replacement cluster is built. Do not pre-commit to a name.

## Design for Portability

Both clusters work the same way: installed to disk, disk-first boot, PXE for install and recovery, config pushed from `talos-config`, and upgrades through `talosctl upgrade` tasks. **Sidero Omni is rejected** (BSL license), and no in-cluster upgrade controller is used. An API-driven manager that owns config, versions and provisioning is wanted in future, and **Medea's open replacement is the preferred option when it exists**. Cluster API with a bare-metal provider is the other known route, but it is heavy for two small clusters and prefers creating clusters over adopting them.

Principles to keep that door open:

1. **Keep the PXE layer thin and replaceable.** `dnsmasq` + static HTTP with a single `autoexec.ipxe` can be repointed at a Medea (or other) image by changing one file. Avoid heavier layers such as Matchbox.
2. **Do not use PXE-server-specific features** (templating, per-MAC groups) beyond "serve this kernel and initramfs".
3. **Keep machine config as plain Talos format in Git**, layered as shared, hardware, and cluster patches (per [Talos Multi-Cluster Architecture](talos-multi-cluster.md)), so any future manager can consume it.
4. **Keep secrets out of the PXE path.** Configs are pushed, never served from `ps02sn`.
5. **Keep a node inventory in Git** (MAC, role, hostname, DHCP reservation, per cluster). Any future manager needs the same machine-to-role mapping.
6. **Keep PXE at the cluster version.** `mise run check` verifies the PXE pin matches `talos_version`, so recovery installs never come up on an old image.

**Who owns the OS version:** the running version is owned by `talos-config` (`talos_version`), applied with `mise` tasks (`node:upgrade`, `cluster:upgrade-k8s`) on both clusters. PXE only serves the matching image for installs. The `talosctl upgrade --drain` failure noted in [Critical Service High Availability](worker-node-ha.md) is handled by those tasks.

## Medea OS Adoption Criteria

Re-evaluate on each Talos minor release and each Medea milestone. Adopt only when **all** of the following hold:

1. **Upgrade path:** a documented in-place upgrade from a running Talos node (`talosctl upgrade`-style image swap that keeps `STATE`, `EPHEMERAL`, `etcd` and machine config), validated first on `cl02tl`.
2. **Config compatibility:** accepts existing Talos machine configs, so `talos-config` patches and the `CLUSTER=<name>` workflow need only trivial changes.
3. **Image tooling:** an image factory equivalent (or a self-hostable one) supporting the required extensions (Intel iGPU, NUT, Tailscale, `rpi_generic`) and PXE artifacts for `amd64` and `arm64`, with **no dependency on BSL-licensed components** such as Omni or the hosted Discovery Service.
4. **Governance:** an independent organization, a release cadence, and security patch turnaround comparable to Talos.
5. **Rollback:** the node can return to the previous Talos image without data loss.

## Triggers to Accelerate

Move up the evaluation if any of these occur:

- Talos stops publishing open-source releases or Image Factory artifacts, or licenses core components (not just Omni/Discovery) under restrictive terms.
- Community fork maintainers announce the hard fork, or Talos security fixes stop landing in the open-source tree.
- Sidero Labs removes features the homelab depends on (PXE artifacts, extensions, `talosctl` API).

## Migration Path (When Criteria Are Met)

1. **Pilot on `cl02tl`:** upgrade one Raspberry Pi worker in place to Medea OS, then a control plane, with the [upgrade tasks](cl02tl-rpi-pxe-boot.md#4-upgrades-keeping-pxe-current). If in-place upgrade is not supported, PXE install a wiped worker with the Medea image instead. A failed node rolls back with `talosctl rollback` or is reinstalled from the previous Talos PXE image.
2. **Soak** for several weeks with the stateless workloads.
3. **`cl01tl`:** upgrade workers first (one at a time, using the [worker HA tiers](worker-node-ha.md)), then control planes one at a time, verifying `etcd` quorum and Rook-Ceph health between each.
4. Update `talos-config`, its skill and rules, and these docs. Close INF-123.

> [!NOTE]
> Nothing in this roadmap needs to be done now. The only near-term work is the `cl02tl` PXE rollout, which is Talos-based.

## Sources

- [Medea](https://medea.systems/)
- [Talos Linux](https://www.talos.dev/)
