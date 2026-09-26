---
title: ps02sn
description: Synology RS2418RP+ network attached storage host
icon: simple/synology
---

# ps02sn

## Overview

`ps02sn` is a rack-mounted [Synology RS2418RP+](../../Hardware/synology-nas.md) NAS providing centralized NFS/iSCSI storage volumes, backup repositories, and containerized Docker services.

## Applications

<div class="grid cards" markdown>

- :material-cube-outline:{ .lg .middle } **[Garage](garage.md)**

    ***

    Distributed, lightweight S3-compatible object storage daemon running on native storage volumes.

    [:octicons-arrow-right-24: View Garage Documentation](garage.md)

- :simple-grafana:{ .lg .middle } **[Alloy](alloy.md)**

    ***

    Grafana Alloy telemetry collector gathering system metrics, logs, and traces from the Synology host.

    [:octicons-arrow-right-24: View Alloy Documentation](alloy.md)

- :material-monitor-dashboard:{ .lg .middle } **[Komodo Periphery](komodo-periphery.md)**

    ***

    Periphery agent enabling deployment orchestration and container management via Komodo.

    [:octicons-arrow-right-24: View Komodo Documentation](komodo-periphery.md)

- :simple-prometheus:{ .lg .middle } **[Node Exporter](node-exporter.md)**

    ***

    Prometheus exporter exposing hardware and OS metrics (CPU, memory, disk, network) for scrape pipelines.

    [:octicons-arrow-right-24: View Node Exporter Documentation](node-exporter.md)

</div>
