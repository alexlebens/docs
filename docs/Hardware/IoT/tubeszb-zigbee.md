---
title: TubesZB Zigbee
description: Zigbee radio and coordinator
icon: simple/zigbee
---

<h1 align="center">TubesZB EFR32 MGM21</h1>

<figure markdown="span">
  ![TubesZB EFR32 MGM21](/images/devices/tubeszb-zigbee.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Zigbee coordinator designed to connect to the network via Power over Ethernet (PoE).</figcaption>
</figure>

</br>

## Notes

By using PoE, it can be placed anywhere in the home to maximize Zigbee coverage while avoiding the USB interference issues commonly found when coordinators are plugged directly into a server. Works great with [Home Assistant](../../Applications/cl01tl/home-assistant).

The big advantage is being able to bridge Zigbee devices into the network so I don't need to manage passing a USB device into the cluster.

## Vendor Information

[Product Page](https://tubeszb.com/product/efr32-mgm21-poe-coordinator/){ .md-button .md-button--primary }

### Specifications

#### Core Hardware

| Type         | Value                            |
| :----------- | :------------------------------- |
| Radio Module | Silicon Labs MGM210PA32JIA2      |
| Interface    | Olimex ESP32-PoE                 |
| Power        | PoE (Power over Ethernet) or USB |

#### Radio Specifications

| Type      | Value                     |
| :-------- | :------------------------ |
| Frequency | 2.4 GHz                   |
| TX Power  | Up to +20 dBm             |
| Processor | 32-bit ARM Cortex-M33     |
| Memory    | 1024 kB Flash / 96 kB RAM |

#### Firmware & Integrations

| Type          | Value                                       |
| :------------ | :------------------------------------------ |
| Firmware      | Zigbee EZSP (EmberZNet Serial Protocol) NCP |
| Compatibility | Home Assistant (ZHA), Zigbee2MQTT           |
| Control       | Fully local control, no cloud dependency    |
