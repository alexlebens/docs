---
title: PiKVM
description: IP KVM
icon: material/monitor-share
---

<h1 align="center">PiKVM v3.3</h1>

<figure markdown="span">
  ![PiKVM v3.3](../../images/devices/pikvm-v3.jpg){ width="300" loading=lazy }
  <figcaption>IP KVM that allows for remote connection and control of PCs as directly connected with a keyboard and mouse.</figcaption>
</figure>

<div align="center">
  <a href="https://pikvm.alexlebens.net/" class="md-button md-button--app">Device Web Page</a>
</div>

</br>

## Notes

Bought the PiKVM v3.3 HAT for Raspberry Pi 4 from [PiShop](https://www.pishop.us/product/pikvm-v3-hat-for-raspberry-pi-4/). Also a [steel case](https://www.pishop.us/product/steel-case-for-pikvm) from there as well.

## HDMI Switch

The PiKVM supports controlling an external KVM switch so it can operate multiple different devices. Currently I use [this one I bought on Amazon](https://www.amazon.com/dp/B09ZKZK7ZB)

This supports controlling 4 other HDMI + keyboard devices. I use it for the 3 mini PCs that are workers in my cluster. Since the PiKVM supports uploading ISO images I can manage updates if the CLI fails or I need more control over the boot process.

In the future I plan on replacing the RasperberryPis with NUCs and growing to a total of 7 mini PCs. This means I will likely get a 8 port KVM that PiKVM supports.

## Vendor Information

[Docs Page](https://docs.pikvm.org/v3/){ .md-button .md-button--primary }

PiKVM is a feature-rich, production-grade, open-source, Raspberry Pi based KVM-over-IP device. It allows you to turn your computer on or off, restart it, configure the UEFI/BIOS, and even reinstall the OS using the Virtual CD-ROM or flash drive.

PiKVM uses your remote keyboard and mouse to simulate a local keyboard, mouse, and monitor, which are then presented in a web browser as if you were working on a remote system directly.
