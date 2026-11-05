---
title: talos-ix7-xku
description: Intel NUC mini pc used as a Talos worker
icon: lucide/hard-drive
---

<h1 align="center">talos-ix7-xku</h1>

<figure markdown="span">
  ![talos-ix7-xku](/images/devices/intel-nuc-10.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Intel NUC mini pc used as a Talos worker.</figcaption>
</figure>

</br>

## Notes

Intel NUC 10 Performance NUC10i7FNHN Barebone System. Used as a node in the Talos Kubernetes cluster (`10.232.1.23`, physically located on the right).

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

[Product Page](https://www.intel.com/content/www/us/en/products/sku/214614/intel-nuc-10-performance-kit-nuc10i7fnhn/specifications.html){ .md-button .md-button--primary }

### Specifications

#### Core Specifications

| Type      | Value                                       |
| :-------- | :------------------------------------------ |
| Processor | Intel Core i7-10710U (6 Cores / 12 Threads) |
| Frequency | 1.1 GHz Base – 4.7 GHz Turbo                |
| Cache     | 12 MB Intel Smart Cache                     |
| Graphics  | Intel UHD Graphics (300 MHz – 1.15 GHz)     |
| Memory    | 2x DDR4-2666 SO-DIMM sockets (Up to 64 GB)  |
| Storage   | 1x M.2 NVMe slot, 1x 2.5" SATA3 drive bay   |

#### Connectivity & Ports

| Type       | Value                                                              |
| :--------- | :----------------------------------------------------------------- |
| Networking | Intel Wi-Fi 6 AX201, Bluetooth 5.0, Intel I219-V Gigabit Ethernet  |
| Display    | 1x HDMI 2.0a, up to 3 displays                                     |
| Ports      | 1x Thunderbolt 3, 3x USB 3.2 Gen 2 Type-A, 1x USB 3.2 Gen 2 Type-C |
| Media      | Full-size SDXC slot                                                |
