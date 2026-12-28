---
title: 3U Consumer NAS Build Specification
description: Low-idle-power 3U rackmount Debian ZFS and Garage S3 NAS hardware specification, live component pricing, and expansion roadmap
icon: material/nas
---

<h1 align="center">3U Consumer NAS Build Specification</h1>

<figure markdown="span">
  ![3U Consumer NAS](/images/server.png){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Low-idle-power 3U rackmount NAS design for Debian Linux, ZFS storage pools, and Garage S3 object storage.</figcaption>
</figure>

</br>

## Overview & Topology

This plan specifies a consumer-grade, low-idle-power **3U rackmount NAS** designed for **Debian Linux**, **ZFS**, and **[Garage S3](../Configuration/object-storage.md)** object storage, while retaining native expansion paths for mirrored NVMe metadata/cache tiers and 10GbE SFP+ networking.

- **Target Workload:** Debian Linux + ZFS Pool + Garage S3 Object Storage
- **Design Priorities:** Low idle power draw, 3U rack form factor (full-height PCIe support), native NVMe and 10GbE SFP+ expansion paths

```mermaid
flowchart TD
    CPU["Intel Core i3-12100<br/>(4-Core / iGPU / Noctua NH-L9i-17xx)"] --> MB["ASRock B760M Pro RS/D4 WiFi<br/>(16GB DDR4-3200)"]
    MB -->|"PCIe 4.0 x16 (Open)"| NIC["Future 10GbE SFP+ NIC<br/>(ConnectX-3/4 or Intel X520)"]
    MB -->|"M2_1 / M2_2 / M2_3"| NVMe["Boot NVMe (128GB P300)<br/>Future: Mirrored NVMe Cache/Metadata"]
    MB -->|"Native Intel SATA (0–3)"| Primary["Active ZFS Dataset + Parity Drives"]
    MB -->|"PCIe → ASM1166 (6-Port SATA)"| Expansion["Expansion Data Drives (~1.5W idle)"]
    Primary --> ZFS["ZFS Pool + Garage S3"]
    Expansion --> ZFS
```

---

## Component Price Matrix (October 2026 Live Sourcing)

| Component           | Exact Item Match                                                                                                                               | Live Price  | Vendor | Condition / Source Verification |
| :------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------- | :---------- | :----- | :------------------------------ |
| **Rack Chassis**    | [Rosewill RSV-Z3014 (3U)](https://www.newegg.com/rosewill-rsv-z3014-black-silver/p/N82E16811147378)                                            | $199.99     | Newegg | New                             |
| **Motherboard**     | [ASRock B760M Pro RS/D4 WiFi](https://www.newegg.com/asrock-b760m-pro-rs-d4-wifi-micro-atx-motherboard-intel-b760-lga-1700/p/N82E16813162109R) | $112.99     | Newegg | Open Box                        |
| **CPU**             | [Intel Core i3-12100 (4-Core / iGPU)](https://www.amazon.com/Intel-i3-12100-Quad-core-Processor-Cache/dp/B09NPJXC4Y)                           | $115.99     | Amazon | New                             |
| **Cooler**          | [Noctua NH-L9i-17xx Low-Profile](https://www.amazon.com/Noctua-NH-L9i-17xx-Premium-Low-Profile-Cooler/dp/B09HDWQAQZ)                           | $44.95      | Amazon | New                             |
| **SATA Card**       | [RIITOP 6-Port PCIe SATA (ASM1166)](https://www.newegg.com/riitop-pce6sat-pcie-to-sata/p/17Z-0061-00021)                                       | $35.99      | Newegg | New                             |
| **RAM**             | [Silicon Power 16GB (2x8GB) 3200MHz](https://www.amazon.com/Silicon-Power-3200MHz-Heatsink-SP016GXLZU320BDAJ7/dp/B07NKYM066)                   | $31.99      | Amazon | New                             |
| **Power Supply**    | [Corsair RM750e (80+ Gold Fully Modular)](https://www.amazon.com/CORSAIR-RM750e-Ready-Modular-Supply/dp/B0FLFGGDK3)                            | $84.99      | Amazon | New                             |
| **Boot Drive**      | [Patriot P300 128GB NVMe M.2](https://www.amazon.com/Patriot-P300-128GB-High-Performance-Low-Power/dp/B082BWY25P)                              | $18.02      | Amazon | New                             |
| **Total Base Cost** | **Estimated Pre-Tax Hardware Footprint**                                                                                                       | **$644.91** |        |                                 |

---

## Strategic Upgrade Map

### 1. Dual NVMe Integration (Future Phase)

- **Current Allocation:** Slot `M2_1` handles the 128GB boot OS. Slots `M2_2` and `M2_3` remain unpopulated.
- **Upgrade Process:** When migrating to a mirrored NVMe cache/metadata pool for Garage S3, transition the Debian base OS onto a standard 2.5" SATA SSD or internal USB DOM. This frees `M2_1` and `M2_3` (or `M2_2`) to host a fast, low-latency mirrored NVMe tier directly wired to the chipset lanes.

### 2. High-Throughput SFP+ Networking

- **Current Allocation:** Primary top PCIe 4.0 x16 slot remains completely open and unblocked.
- **Upgrade Process:** Install a standard full-height PCIe 10GbE network interface card (such as a used enterprise Mellanox ConnectX-3/4 or Intel X520 NIC) into the open top x16 slot.

> [!TIP]
> The 3U Rosewill RSV-Z3014 chassis supports **full-height PCIe expansion brackets**, eliminating the need to source low-profile conversion plates for enterprise 10GbE NICs.

### 3. High-Density Array Mapping

- **Primary Stability Principle:** Connect the 4 most active ZFS dataset drives and the parity drive to the **motherboard's native Intel SATA ports (0–3)**.
- **Expansion Mapping:** Run remaining data drives and future volume expansions off the low-power **ASM1166** controller card (~1.5W idle), balancing minimal idle power draw with peak array signaling reliability.
