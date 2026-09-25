---
title: TubesZB ZWave
description: ZWave radio and coordinator
icon: material/z-wave
---

<h1 align="center">TubesZB Z-Wave PoE Kit</h1>

<figure markdown="span">
  ![TubesZB Z-Wave PoE Kit](/images/devices/tubeszb-zigbee.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A modular solution that allows Z-Wave radio modules to communicate over the network via Power over Ethernet (PoE).</figcaption>
</figure>

</br>

## Notes

It runs ESPHome to act as a TCP serial port. It avoids issues with USB passthrough in virtualized environments like Proxmox. Works with Z-Wave JS UI in [Home Assistant](../../Applications/cl01tl/home-assistant).

The big advantage is being able to bridge Z-Wave devices into the network so I don't need to manage passing a USB device into the cluster.

## Vendor Information

[Product Page](https://tubeszb.com/product/z-wave-poe-kit/){ .md-button .md-button--primary }

### Specifications

#### Core Hardware

| Type      | Value                                           |
| :-------- | :---------------------------------------------- |
| Interface | Olimex ESP32-PoE                                |
| Adapter   | Custom Raspberry Pi GPIO to Olimex UEXT adapter |
| Power     | PoE (Power over Ethernet)                       |
| Enclosure | Custom 3D-printed case                          |

#### Radio Module Options

| Type           | Value                                                        |
| :------------- | :----------------------------------------------------------- |
| Compatibility  | Raspberry Pi GPIO-based Z-Wave modules                       |
| Tested Modules | Zooz 800 Series Long Range (ZAC93), Z-Wave.me RaZberry Pro 7 |

#### Firmware & Integrations

| Type          | Value                                           |
| :------------ | :---------------------------------------------- |
| Firmware      | ESPHome configured as TCP serial port           |
| Compatibility | Z-Wave JS UI (Home Assistant)                   |
| Control       | Fully local control, VM-friendly network serial |
