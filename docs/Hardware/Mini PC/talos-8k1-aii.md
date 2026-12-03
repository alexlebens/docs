---
title: talos-8k1-aii
description: Intel NUC 11 Pro mini pc used as a Talos control plane and workload node
icon: lucide/hard-drive
---

<h1 align="center">talos-8k1-aii</h1>

<figure markdown="span">
  ![talos-8k1-aii](/images/devices/intel-nuc-10.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Intel NUC 11 Pro mini pc used as a Talos control plane and workload node.</figcaption>
</figure>

</br>

## Notes

Intel NUC 11 Pro `NUC11TNHv5` Barebone System. Used as a control plane and workload node in the Talos Kubernetes cluster (`10.232.1.15`, physically located on the right).

[PiKVM](../Raspberry%20Pi/pikvm) is used for IP KVM access.

The SATA disk is used by [Rook](../../Applications/cl01tl/rook-ceph) for the storage cluster.

The NVME is used by the OS, Ephemeral storage, and fast [Local Storage](../../Applications/cl01tl/local-path-provisioner.md).

### Installed Components

| Component           | Model                                                              | Description                                       |
| :------------------ | :----------------------------------------------------------------- | :------------------------------------------------ |
| **Network Adapter** | [Sonnet Solo 10G](https://www.amazon.com/dp/B07N327RJ2)            | Thunderbolt 3 to SFP+ 10 Gigabit Ethernet Adapter |
| **Memory**          | [Samsung 32GB DDR4](https://www.amazon.com/dp/B07N124XDS)          | Dual DIMMs for memory                             |
| **NVMe Storage**    | [Samsung 970 EVO 500GB](https://www.amazon.com/dp/B07BN4NJ2J?th=1) | M.2 NVMe SSD for fast storage                     |
| **SATA Storage**    | [Samsung 870 EVO 2TB](https://www.amazon.com/dp/B08QB93S6R)        | 2.5 Inch SATA III SSD for bulk storage            |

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

| Type       | Value                                                                      |
| :--------- | :------------------------------------------------------------------------- |
| Networking | Intel Wi-Fi 6 AX201, Bluetooth 5.2, Intel i225-LM 2.5GbE                   |
| Display    | 2x HDMI 2.0b, 2x DisplayPort 1.4a via Type-C (up to 4 displays)            |
| Ports      | 1x Thunderbolt 4, 1x Thunderbolt 3, 3x USB 3.2 Gen 2 Type-A, 1x USB 2.0    |
