---
title: Shelly Plug
description: >-
    Shelly Plug Prometheus exporter.
icon: simple/shelly
---

<h1 align="center">Shelly Plug</h1>

<figure markdown="span">
  ![Shelly Plug](/images/logos/shelly.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Monitors the homelab's electricity usage by collecting metrics of smart plugs.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyfiosq2xhcf?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Can provide historical wattage use and dynamic electricity cost calculations for Shelly plugs (such as `it05sp` and `it07sp`) monitoring homelab devices and servers. Rates dynamically adjust according to Xcel Energy Minnesota Time-of-Use schedules (On-Peak vs. Off-Peak). Metrics are scraped and evaluated by [Prometheus](./kube-prometheus-stack.md) with a dedicated dashboard in [Grafana](./grafana-operator.md).

Plugs are connected to the homelab UPS and desktop surge protector to monitor total power consumption of each set of devices.

### Key Features

- **Energy Telemetry & Cost Modeling:** Collects live wattage, voltage, and cumulative kilowatt-hour usage, applying time-of-use cost calculations.
- **Dedicated Exporter Controllers:** Runs parallel PHP-based scrapers targeting discrete physical smart plugs across the internal network.
- **External Routing:** Exposes Shelly web administration interfaces via Gateway API `HTTPRoute`s backed by `TraefikService` and `ExternalName` Services.
- **Observability:** Metrics scraped via `ServiceMonitor` definitions and visualized via automated Grafana operator dashboards and alerts.

## Deployed Resources

| Component              | Details                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `4m` CPU / `60Mi` Memory                                                              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`sp-desktop.alexlebens.dev, sp-server.alexlebens.dev`) |
| **Observability**      | ServiceMonitor, Grafana Dashboard                                                     |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/shelly-plug)
- **App Sources:**
    - [github.com/geerlingguy/shelly-plug-prometheus](https://github.com/geerlingguy/shelly-plug-prometheus)
    - [hub.docker.com/r/alpine/git](https://hub.docker.com/r/alpine/git)
    - [hub.docker.com/_/php](https://hub.docker.com/_/php)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
