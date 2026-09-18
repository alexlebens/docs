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

Can provide historical wattage use of the Shelly plug which the entire homelab's electricity passes through. Metrics are scraped by [Prometheus](./kube-prometheus-stack.md) with a neat dashboard in [Grafana](./grafana-operator.md).

## Deployed Resources

| Component              | Details                              |
| ---------------------- | ------------------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory             |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block) |
| **Observability**      | ServiceMonitor, Grafana Dashboard    |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/shelly-plug)
- **App Sources:**
    - [github.com/geerlingguy/shelly-plug-prometheus](https://github.com/geerlingguy/shelly-plug-prometheus)
    - [hub.docker.com/r/alpine/git](https://hub.docker.com/r/alpine/git)
    - [hub.docker.com/_/php](https://hub.docker.com/_/php)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
