---
title: talos-epi-gqb
description: Intel NUC 11 Pro mini pc used as a Talos control plane node
icon: lucide/hard-drive
---

<h1 align="center">talos-epi-gqb</h1>

<figure markdown="span">
  ![talos-epi-gqb](/images/devices/intel-nuc-10.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Intel NUC 11 Pro mini pc used as a Talos control plane node.</figcaption>
</figure>

</br>

## Notes

Intel NUC 11 Pro `NUC11TNHv5` Barebone System. Used as a control plane node in the Talos Kubernetes cluster (`10.236.0.13`). Runs the Kubernetes control plane, a Rook-Ceph monitor (`rook-mon-node`), and pinned stateful workloads (CloudNativePG, Valkey, MongoDB).

The NVMe drive is used by the OS, Ephemeral storage (`150 GiB`), and [TopoLVM](../../Applications/cl01tl/topolvm.md) (`local-storage`). No SATA OSD disk is installed.

### Installed Components

| Component        | Model                                   | Description                                         |
| :--------------- | :-------------------------------------- | :-------------------------------------------------- |
| **Memory**       | Samsung 32GB DDR4 (`M471A4G43MB1-CTD`)  | Single 32GB DDR4-2666 SO-DIMM                       |
| **NVMe Storage** | TeamGroup 500GB NVMe (`TM8FPK500G`)     | M.2 NVMe SSD for OS, ephemeral, and TopoLVM storage |

## Vendor Information

[Product Page](https://www.intel.com/content/www/us/en/products/sku/205593/intel-nuc-11-pro-kit-nuc11tnhv5/specifications.html){ .md-button .md-button--primary }

### Specifications

#### Core Specifications

| Type      | Value                                             |
| :-------- | :------------------------------------------------ |
| Processor | Intel Core i5-1145G7 vPro (4 Cores / 8 Threads)   |
| Frequency | 2.6 GHz Base – 4.4 GHz Turbo                      |
| Cache     | 8 MB Intel Smart Cache                            |
| Graphics  | Intel Iris Xe Graphics (Up to 1.30 GHz)           |
| Memory    | 2x DDR4-3200 SO-DIMM sockets (Up to 64 GB)        |
| Storage   | 1x M.2 NVMe slot, 1x M.2 SATA slot, 1x 2.5" SATA3 |

#### Connectivity & Ports

| Type       | Value                                                                   |
| :--------- | :---------------------------------------------------------------------- |
| Networking | Intel Wi-Fi 6 AX201, Bluetooth 5.2, Intel i225-LM 2.5GbE                |
| Display    | 2x HDMI 2.0b, 2x DisplayPort 1.4a via Type-C (up to 4 displays)         |
| Ports      | 1x Thunderbolt 4, 1x Thunderbolt 3, 3x USB 3.2 Gen 2 Type-A, 1x USB 2.0 |
