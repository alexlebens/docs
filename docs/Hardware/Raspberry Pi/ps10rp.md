---
title: ps10rp
description: RaspberryPi 4 used as a mini NAS for remote backups
icon: simple/raspberrypi
---

<h1 align="center">ps10rp</h1>

<figure markdown="span">
  ![PiBox](/images/devices/pibox.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A mini NAS enclosure powered by KubeSail PiBox, used for remote backups.</figcaption>
</figure>

</br>

## Notes

Raspberry Pi 4 Compute Module (8GB) running as a mini NAS for remote backups using the KubeSail PiBox enclosure. The 2 2TB disks are in RAID1 as a mirror to ensure durability.

Often referenced as the "remote" backup target for S3. Also runs a "remote" Gitea instance for code backups.

Deployed into the home network as well for separation.

### Host Configuration & Hardening

The 2-drive Btrfs RAID1 array (`/mnt/data`, backing all Docker volumes and `/mnt/data/docker/btrfs`) consists of `/dev/sda` (Samsung PM863a `MZ7LM1T9HMJP-00003`) and `/dev/sdb` (Crucial MX500 `CT2000MX500SSD1`) behind the PiBox ASMedia ASM1061 PCIe-to-SATA controller.

See [PiBox Storage & Kernel Hardening (`ps10rp`)](../../Infrastructure/Configuration/pibox-storage-hardening.md) for the required kernel command-line quirks (`libata.force=1.00:noncqtrim pcie_aspm=off`), systemd mount options, BCM2835 hardware watchdog, persistent `journald` settings, and Garage SQLite recovery runbook.

## Vendor Information

[PiBox Docs](https://docs.kubesail.com/pibox/){ .md-button .md-button--primary }
[Raspberry Pi Product Page](https://www.raspberrypi.com/products/raspberry-pi-4-model-b/){ .md-button }

### Specifications

#### Core Specifications

| Type        | Value                                                      |
| :---------- | :--------------------------------------------------------- |
| Processor   | Broadcom BCM2711, Quad-core Cortex-A72 (ARM v8) 64-bit SoC |
| Clock Speed | 1.5GHz                                                     |
| RAM         | 8GB LPDDR4-3200 SDRAM                                      |

#### Connectivity

| Type      | Value                                                  |
| :-------- | :----------------------------------------------------- |
| Wireless  | Dual-band 2.4GHz and 5.0GHz IEEE 802.11ac wireless LAN |
| Bluetooth | Bluetooth 5.0, BLE                                     |
| Ethernet  | Gigabit Ethernet                                       |
| USB       | 2 × USB 3.0 ports, 2 × USB 2.0 ports                   |

#### Video & Audio

| Type             | Value                                                       |
| :--------------- | :---------------------------------------------------------- |
| Display Output   | 2 × micro HDMI ports (up to 4Kp60)                          |
| Multimedia       | H.265 (4Kp60 decode), H.264 (1080p60 decode/1080p30 encode) |
| Audio/Video Port | 4-pole stereo audio and composite video port                |

#### Expansion & Power

| Type        | Value                                                |
| :---------- | :--------------------------------------------------- |
| GPIO        | Standard 40-pin GPIO header                          |
| Storage     | MicroSD card slot                                    |
| Power Input | 5V/3A DC via USB-C                                   |
| PoE         | Power over Ethernet supported (via separate PoE HAT) |
