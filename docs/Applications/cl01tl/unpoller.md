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

Scrapes Unifi for metrics into a [Grafana](./grafana-operator.md) dashboard.

I usually just go to the UniFi page, but this is useful for historical analysis.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `10m` CPU / `20Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v5.2.10`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/unpoller)
- **App Sources:**
    - [github.com/unpoller/unpoller](https://github.com/unpoller/unpoller)
    - [github.com/unpoller/unpoller/pkgs/container/unpoller](https://github.com/unpoller/unpoller/pkgs/container/unpoller)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template/values.yaml)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
