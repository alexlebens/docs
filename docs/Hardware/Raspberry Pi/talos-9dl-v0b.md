---
title: talos-9dl-v0b
description: Raspberry Pi 4 used as Talos control server
icon: simple/raspberrypi
---

<h1 align="center">talos-9dl-v0b</h1>

<figure markdown="span">
  ![Raspberry Pi 4](../../images/devices/raspberry-pi-4.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Raspberry Pi 4 Model B (8GB).</figcaption>
</figure>

</br>

## Notes

Raspberry Pi 4 Model B (8GB) used as a control plane node in the Talos Kubernetes cluster.

Powered using the POE Hat and the [POE swtich](../Ubiquity/switch-24-poe.md).

Should be replaced by mini PCs in the future since these are hitting resource limits.

## Vendor Information

[Product Page](https://www.raspberrypi.com/products/raspberry-pi-4-model-b/){ .md-button .md-button--primary }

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
