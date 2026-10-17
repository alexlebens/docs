---
title: Speedtest Exporter
description: >-
    Simple Speedtest exporter for Prometheus written in Python using the official CLI from Ookla.
icon: simple/speedtest
---

<h1 align="center">Speedtest Exporter</h1>

<figure markdown="span">
  ![Speedtest Exporter](/images/logos/speedtest.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Speedtest Exporter](/images/logos/speedtest-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Metrics exporter for Prometheus written in Python using the official CLI from Ookla.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyfr7yj57ggd?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

!!! warning

    Do not run this too frequently as it consumes large amounts of data to run the test.

## Notes

Tests internet speed and generates metrics.

Exports metrics to Prometheus.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `10m` CPU / `30Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.4`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/speedtest-exporter)
- **App Sources:**
    - [github.com/MiguelNdeCarvalho/speedtest-exporter](https://github.com/MiguelNdeCarvalho/speedtest-exporter)
    - [github.com/miguelndecarvalho/speedtest-exporter/pkgs/container/speedtest-exporter](https://github.com/miguelndecarvalho/speedtest-exporter/pkgs/container/speedtest-exporter)
    - [gitlab.com/alexander-chernov/helm/speedtest-exporter](https://gitlab.com/alexander-chernov/helm/speedtest-exporter)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
