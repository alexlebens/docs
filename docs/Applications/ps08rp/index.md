---
title: ps08rp
description: Raspberry Pi 4 dedicated to core network services, time, and DNS
icon: simple/raspberrypi
---

# ps08rp

## Overview

`ps08rp` is a dedicated [Raspberry Pi 4 (8GB)](../../Hardware/Raspberry%20Pi/ps08rp.md) powered via PoE. It operates independently of the main Kubernetes cluster to guarantee DNS, NTP, and UPS monitoring availability even during cluster maintenance.

## Applications

<div class="grid cards" markdown>

- :material-shield-check:{ .lg .middle } **[Blocky](blocky.md)**

    ***

    Fast and lightweight DNS proxy and ad-blocker serving local resolution across home subnets.

    [:octicons-arrow-right-24: View Blocky Documentation](blocky.md)

- :material-wrench-clock:{ .lg .middle } **[Chrony](chrony.md)**

    ***

    Authoritative local NTP/NTS time server with automated Cloudflare DNS Let's Encrypt certificates.

    [:octicons-arrow-right-24: View Chrony Documentation](chrony.md)

- :material-power-plug:{ .lg .middle } **[NUT Server](nut-server.md)**

    ***

    Network UPS Tools server interfacing with the Eaton 5PX UPS over USB to broadcast power events.

    [:octicons-arrow-right-24: View NUT Documentation](nut-server.md)

- :simple-grafana:{ .lg .middle } **[Alloy](alloy.md)**

    ***

    Grafana Alloy telemetry agent gathering system telemetry and shipping metrics to central storage.

    [:octicons-arrow-right-24: View Alloy Documentation](alloy.md)

- :simple-prometheus:{ .lg .middle } **[Blackbox Exporter](blackbox-exporter.md)**

    ***

    Blackbox probing agent executing ICMP, HTTP, and TCP endpoint probes across the LAN.

    [:octicons-arrow-right-24: View Blackbox Documentation](blackbox-exporter.md)

- :simple-prometheus:{ .lg .middle } **[Node Exporter](node-exporter.md)**

    ***

    Host-level hardware and kernel metric exporter scraped by Prometheus.

    [:octicons-arrow-right-24: View Node Exporter Documentation](node-exporter.md)

</div>
