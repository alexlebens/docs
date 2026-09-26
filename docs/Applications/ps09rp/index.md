---
title: ps09rp
description: Raspberry Pi 4 dedicated to live media streaming and edge time services
icon: simple/raspberrypi
---

# ps09rp

## Overview

`ps09rp` is a dedicated [Raspberry Pi 4 (8GB)](../../Hardware/Raspberry%20Pi/ps09rp.md) deployed to serve high-reliability audio streaming and secondary edge DNS and NTP services.

## Applications

<div class="grid cards" markdown>

- :material-cast-audio:{ .lg .middle } **[MediaMTX](mediamtx.md)**

    ***

    Zero-dependency real-time live audio/video streaming media server and daemon.

    [:octicons-arrow-right-24: View MediaMTX Documentation](mediamtx.md)

- :material-wrench-clock:{ .lg .middle } **[Chrony](chrony.md)**

    ***

    Authoritative local NTP/NTS time server running alongside ps08rp for high-availability time sync.

    [:octicons-arrow-right-24: View Chrony Documentation](chrony.md)

- :material-shield-check:{ .lg .middle } **[Blocky](blocky.md)**

    ***

    Secondary standalone DNS proxy and ad-blocker instance for network-wide redundancy.

    [:octicons-arrow-right-24: View Blocky Documentation](blocky.md)

- :simple-grafana:{ .lg .middle } **[Alloy](alloy.md)**

    ***

    Telemetry collector for metrics, logs, and system statistics forwarding.

    [:octicons-arrow-right-24: View Alloy Documentation](alloy.md)

- :simple-prometheus:{ .lg .middle } **[Blackbox Exporter](blackbox-exporter.md)**

    ***

    Network availability and probing agent monitoring local services and latency.

    [:octicons-arrow-right-24: View Blackbox Documentation](blackbox-exporter.md)

- :simple-prometheus:{ .lg .middle } **[Node Exporter](node-exporter.md)**

    ***

    Hardware metrics exporter exposing system stats to the central Prometheus scraper.

    [:octicons-arrow-right-24: View Node Exporter Documentation](node-exporter.md)

</div>
