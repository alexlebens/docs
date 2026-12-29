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

The Kube Prometheus Stack provides comprehensive cluster monitoring, alerting, and telemetry collection across both in-cluster workloads and external homelab infrastructure. Telemetry is collected by Prometheus, long-term metric blocks are shipped to Garage S3 via a [Thanos](./thanos.md) sidecar, and alerts are routed through Alertmanager to [ntfy](./ntfy.md).

### Architecture & Core Components

- **Prometheus Core (`prometheus-operated`)**: Stateful monitoring engine scraping cluster endpoints, evaluating alerting and recording rules, and maintaining local TSDB storage on Ceph RBD (`150Gi`).
- **Thanos Sidecar**: Runs alongside Prometheus to upload immutable 2-hour TSDB blocks to Garage S3 (`ps02sn`) and exposes a gRPC Store API for global query federation via Thanos Query.
- **Alertmanager (`alertmanager-operated`)**: Handles alert deduplication, grouping, silencing, and notification dispatching.
- **ntfy-alertmanager Forwarder**: Custom webhook bridge (`xenrox/ntfy-alertmanager`) that receives alerts from Alertmanager and posts formatted notifications to self-hosted [ntfy](./ntfy.md), using Valkey for alert deduplication and state caching.
- **Valkey Cache**: Clustered Redis-compatible cache supporting `ntfy-alertmanager` state tracking.
- **Kube State Metrics & Node Exporter**: Generates cluster-level resource metrics (deployments, pods, nodes) and bare-metal host telemetry across all Talos Linux cluster nodes.
- **Provisioned Grafana Dashboards**: Ships core cluster and platform dashboards via `common-helpers`, covering Nodes, Temperatures, Pods, Etcd, Kubernetes Control Plane & Kubelet, Prometheus & Alertmanager, Valkey, Cloudflared Tunnels, Meilisearch, PiKVM, Eaton UPS, AirGradient, and Windows Hosts.

### External Scrapes & Observability

External bare-metal hosts and standalone IoT hardware are integrated directly via dedicated `ScrapeConfig` custom resources:

- **Host Metrics (`external-nodes`)**: Scrapes `node_exporter` on external Raspberry Pis (`ps08rp`, `ps09rp`, [ps10rp](../../Hardware/Raspberry%20Pi/ps10rp.md) via Tailscale) and Synology NAS (`ps02sn`).
- **External Alloy Agents**: Collects system metrics from Grafana Alloy instances running on `ps08rp`, `ps09rp`, `ps02sn`, and `ps10rp`.
- **DNS Infrastructure**: Scrapes PowerDNS metrics on local DNS resolvers (`ps08rp`, `ps09rp`).
- **Hardware & Power Telemetry**: Monitors Eaton UPS runtime, battery charge, and power consumption via `nut-exporter` (`ps08rp`), and server remote management via [PiKVM](../../Hardware/Raspberry%20Pi/pikvm.md) (`dv02kv`).
- **IoT & Environment**: Ingests temperature, humidity, CO2, and PM2.5 metrics from [AirGradient One](../../Hardware/IoT/airgradient-one.md) monitors (`it01ag`).
- **Distributed Storage**: Scrapes Garage S3 storage engine metrics from [ps10rp](../../Hardware/Raspberry%20Pi/ps10rp.md) over Tailscale using bearer token authentication, and hosts the centralized `garage` `PrometheusRule` covering availability, storage, cluster health, and quota alerts across `ps02sn`, `cl01tl` (`cluster-b`), and `ps10rp`.
- **Synthetic Blackbox Probes**: In-cluster and external Blackbox probers continuously monitor HTTP 2xx uptime for all core cluster endpoints and public ingress routes.

### Authentication & Security

- **Pocket ID (OIDC SSO)**: Both Prometheus and Alertmanager Web interfaces are protected by [Pocket ID](./pocket-id-operator.md) through dedicated `oauth2-proxy` sidecars.
- **Subchart Provisioning**: Managed by two aliased `pocket-id-client` subcharts (`pocket-id-prometheus` and `pocket-id-alertmanager`) enforcing PKCE, automated secret sync, and `platform-admin` group authorization.
- **Hardened Runtime**: `ntfy-alertmanager` runs as non-root (`runAsUser: 65534`) with a read-only root filesystem, dropped capabilities, and an `emptyDir` mount for `/tmp`.
- **Declarative Secret Delivery**: All external API credentials, S3 object storage configurations, and webhook secrets are dynamically synced from OpenBao using External Secrets Operator.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `567m` CPU / `6.4Gi` Memory                                                              |
| **Storage Requested**  | 151Gi Total &mdash; `150Gi` (ceph-block), `1Gi` (local-path)                             |
| **Connectivity**       | HTTPRoute via traefik-gateway (`alertmanager.alexlebens.dev, prometheus.alexlebens.dev`) |
| **Database / Cache**   | Valkey Cache                                                                             |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `96.11.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kube-prometheus-stack)
- **App Sources:**
    - [github.com/prometheus/prometheus](https://github.com/prometheus/prometheus)
    - [github.com/prometheus-operator/kube-prometheus](https://github.com/prometheus-operator/kube-prometheus)
    - [git.xenrox.net/~xenrox/ntfy-alertmanager/](https://git.xenrox.net/~xenrox/ntfy-alertmanager/)
    - [hub.docker.com/r/xenrox/ntfy-alertmanager](https://hub.docker.com/r/xenrox/ntfy-alertmanager)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-operator-crds)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/kube-prometheus-stack](https://github.com/prometheus-community/helm-charts/tree/main/charts/kube-prometheus-stack)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
