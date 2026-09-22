---
title: Shelly Plug
description: >-
    Shelly Plug Prometheus exporter.
icon: simple/shelly
---

<h1 align="center">Shelly Plug</h1>

<figure markdown="span">
  ![Shelly Plug](../images/logos/shelly.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Monitors the homelab's electricity usage by collecting metrics of smart plugs.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyfiosq2xhcf?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Can provide historical wattage use and dynamic electricity cost calculations for Shelly plugs (such as `it05sp` and `it07sp`) monitoring homelab devices and servers. Rates dynamically adjust according to Xcel Energy Minnesota Time-of-Use schedules (On-Peak vs. Off-Peak). Metrics are scraped and evaluated by [Prometheus](./kube-prometheus-stack.md) with a neat dashboard in [Grafana](./grafana-operator.md).

Plugs are connected to the homelab UPS and desktop surge protector to monitor total power consumption of each set of devices.

## Deployed Resources

| Component              | Details                                                                            |
| ---------------------- | ---------------------------------------------------------------------------------- |
| **Compute (Requests)** | `2m` CPU / `40Mi` Memory (2 replicas)                                              |
| **Storage Requested**  | _None_ (emptyDir)                                                                  |
| **Connectivity**       | IngressRoute via Traefik (`sp-server.alexlebens.dev`, `sp-desktop.alexlebens.dev`) |
| **Observability**      | ServiceMonitor, PrometheusRule (Xcel Energy TOU rates), Grafana Dashboard          |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/shelly-plug)
- **App Sources:**
    - [github.com/geerlingguy/shelly-plug-prometheus](https://github.com/geerlingguy/shelly-plug-prometheus)
    - [hub.docker.com/r/alpine/git](https://hub.docker.com/r/alpine/git)
    - [hub.docker.com/_/php](https://hub.docker.com/_/php)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
