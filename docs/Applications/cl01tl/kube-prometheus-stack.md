---
title: Kube Prometheus Stack
description: >-
    Prometheus, a Cloud Native Computing Foundation project, is a systems and service monitoring system.
icon: simple/prometheus
---

<h1 align="center">Prometheus</h1>

<figure markdown="span">
  ![Prometheus](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Cloud Native Computing Foundation project, is a systems and service monitoring system.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoye2rh0qhogd?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://grafana.alexlebens.dev/goto/cfoye6enmn2tcf?orgId=1" class="md-button md-button--grafana">AirGradient Dashboard</a>
  <a href="https://grafana.alexlebens.dev/goto/ffoye7lvie8e8a?orgId=1" class="md-button md-button--grafana">Blackbox Dashboard</a>
  <a href="https://alertmanager.alexlebens.dev" class="md-button md-button--app">Alertmanager</a>
  <a href="https://prometheus.alexlebens.dev" class="md-button md-button--app">Prometheus</a>
</div>

</br>

## Notes

Community managed and combined stack for Prometheus metrics, also includes alerting. Long-term metric storage is shipped to Garage S3 (`garage-cluster-a`) via [Thanos](./thanos.md) sidecar. Sends alert notifications through [ntfy](./ntfy).

Blackbox Exporter for monitoring endpoints for uptime.

Scrapping for targets outside of cluster has their ServiceMonitors placed in this chart, such as for IoT devices.

Examples of external Scraping:

- Node metrics
- Tailscale Garage
- [AirGradient](../../Hardware/IoT/airgradient-one)
- [PiKVM](../../Hardware/Raspberry%20Pi/pikvm)
- PowerDNS (`ps08rp`, `ps09rp`)

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `49Mi` Memory                                                                |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                                                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`alertmanager.alexlebens.dev, prometheus.alexlebens.dev`) |
| **Database / Cache**   | Valkey Cache                                                                             |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.94.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kube-prometheus-stack)
- **App Sources:**
    - [github.com/prometheus/prometheus](https://github.com/prometheus/prometheus)
    - [github.com/prometheus-operator/kube-prometheus](https://github.com/prometheus-operator/kube-prometheus)
    - [git.xenrox.net/~xenrox/ntfy-alertmanager/](https://git.xenrox.net/~xenrox/ntfy-alertmanager/)
    - [hub.docker.com/r/xenrox/ntfy-alertmanager](https://hub.docker.com/r/xenrox/ntfy-alertmanager)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/kube-prometheus-stack](https://github.com/prometheus-community/helm-charts/tree/main/charts/kube-prometheus-stack)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
