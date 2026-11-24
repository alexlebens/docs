---
title: UnPoller
description: >-
    Collect your UniFi controller data and report it to an InfluxDB instance, or export it for Prometheus collection.
icon: simple/ubiquiti
---

<h1 align="center">UnPoller</h1>

<figure markdown="span">
  ![UnPoller](/images/logos/ubiquiti-unifi.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Generates metrics from the Ubiquity network devices.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/efoyfxwc8dkaoc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Unpoller connects to the UniFi controller API to poll network devices, client associations, wireless radio health, and traffic statistics for Prometheus metric collection.

### Key Features

- **UniFi Telemetry Polling:** Polls gateways, switches, and access points for bandwidth usage, port statuses, and client connection details.
- **Prometheus Exporter:** Exposes structured Prometheus `/metrics` on port `9130` scraped via `ServiceMonitor`.
- **Grafana Visualization:** Pre-configured with dedicated UniFi network dashboards visualized in [Grafana](./grafana-operator.md).

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `10m` CPU / `25Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v5.10.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/unpoller)
- **App Sources:**
    - [github.com/unpoller/unpoller](https://github.com/unpoller/unpoller)
    - [github.com/unpoller/unpoller/pkgs/container/unpoller](https://github.com/unpoller/unpoller/pkgs/container/unpoller)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
