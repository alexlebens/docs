---
title: ps09rp
description: Raspberry Pi 4 (8GB) subsumed into cl02tl as worker node talos-itp-e01 (10.238.0.21)
icon: simple/raspberrypi
---

<h1 align="center">ps09rp</h1>

<figure markdown="span">
  ![Raspberry Pi 4](/images/devices/raspberry-pi-4.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Raspberry Pi 4 Model B (8GB).</figcaption>
</figure>

</br>

## Notes

Raspberry Pi 4 Model B (8GB), formerly standalone host `ps09rp` (`10.232.1.52`), now running Talos Linux as `cl02tl` worker node **`talos-itp-e01`** (`10.238.0.21`).

Powered using the PoE HAT and the [PoE switch](../Ubiquity/switch-24-poe.md).

Directly connected to the USB microphone (`A28`, ALSA `/dev/snd`), automatically scheduling [`mediamtx`](../../Applications/cl02tl/mediamtx.md) via Node Feature Discovery, `siderolabs/usb-audio-drivers`, and Generic Device Plugin.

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
