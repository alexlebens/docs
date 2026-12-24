---
title: Prometheus Operator CRDs
description: >-
    Prometheus Operator CRDs (ServiceMonitor, PodMonitor, Probe) on cl02tl for declarative scraping by Alloy without running Prometheus Operator.
icon: simple/prometheus
---

<h1 align="center">Prometheus Operator CRDs</h1>

<figure markdown="span">
  ![Prometheus](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Installs <code>monitoring.coreos.com</code> CRDs on <code>cl02tl</code> so workloads can expose <code>ServiceMonitor</code>, <code>PodMonitor</code>, and <code>Probe</code> resources scraped by Alloy.</figcaption>
</figure>

</br>

## Notes

CRD-only chart matching the `prometheus-operator-crds` version deployed in `cl01tl`'s `kube-prometheus-stack` (`34.0.0` / `v0.96.0`). Runs **zero pods** on `cl02tl` and enables [Alloy](alloy.md) to discover `ServiceMonitor`, `PodMonitor`, and `Probe` resources declaratively via `prometheus.operator.*` components.

## Deployed Resources

_CRD-only chart — no workloads or compute requests._

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `Unknown`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/prometheus-operator-crds)
- **App Sources:**
    - [github.com/prometheus-operator/prometheus-operator](https://github.com/prometheus-operator/prometheus-operator)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds)
