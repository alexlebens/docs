---
title: Alloy
description: >-
    Grafana Alloy DaemonSet on cl02tl collecting pod logs and cluster/node metrics for push to cl01tl Loki and Prometheus.
icon: simple/grafana
---

<h1 align="center">Alloy</h1>

<figure markdown="span">
  ![Grafana](/images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Lightweight Grafana Alloy telemetry agent pushing <code>cl02tl</code> logs and metrics to <code>cl01tl</code> with zero local TSDB or storage.</figcaption>
</figure>

</br>

## Notes

Alloy runs as a DaemonSet on `cl02tl` to forward logs and metrics over HTTPS to `cl01tl`, keeping `cl02tl` SD-card writes minimal.

### Telemetry Pipelines

- **Pod Logs → Loki:** Discovers pods on each node (`spec.nodeName`), attaches `cluster="cl02tl"`, `namespace`, `app`, `container`, `pod`, and `node` labels, drops entries older than `1h`, and pushes to `https://loki.alexlebens.dev/loki/api/v1/push`.
- **Node Metrics (`prometheus.exporter.unix`):** Built-in exporter (`cpu`, `cpufreq`, `diskstats`, `filesystem`, `loadavg`, `meminfo`, `netdev`, `stat`, `time`, `uname`) scraped every `30s` with `job="node-exporter"` (no separate `node-exporter` DaemonSet required).
- **cAdvisor / Kubelet Metrics:** Scrapes `/api/v1/nodes/<node>/proxy/metrics/cadvisor` via the Kubernetes API every `30s` using dedicated `alloy-node-metrics` RBAC (`nodes`, `nodes/metrics`, `nodes/proxy`).
- **`kube-state-metrics`:** Discovers and scrapes `kube-state-metrics` in the `kube-state-metrics` namespace every `30s` (clustered across the DaemonSet so each target is scraped once).
- **`ServiceMonitor` / `PodMonitor` / `Probe`:** Uses `prometheus.operator.servicemonitors`, `prometheus.operator.podmonitors`, and `prometheus.operator.probes` backed by [Prometheus Operator CRDs](prometheus-operator-crds.md) (no Prometheus Operator required on `cl02tl`). Alloy runs with native clustering enabled (`alloy-cluster` headless `Service`) so cluster-wide targets are sharded once across the DaemonSet instead of scraped per node.
- **Prometheus Remote Write:** Pushes all metrics with `external_labels = { cluster = "cl02tl" }` to `https://prometheus-write.alexlebens.dev/api/v1/receive` (`thanos-receive` in `cl01tl`'s `thanos` namespace, preserving `cluster="cl02tl"` in Thanos/Grafana). Uses a bounded `queue_config` (`capacity = 5000`, `max_shards = 5`, `max_samples_per_send = 1000`) to prevent memory spikes during `thanos-receive` outages.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `150Mi` Memory (limit `384Mi`) per node         |
| **Workload**           | `DaemonSet` (`alloy`)                                       |
| **RBAC**               | `ClusterRole` / `ClusterRoleBinding` (`alloy-node-metrics`) |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.23.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/alloy)
- **App Sources:**
    - [github.com/grafana/alloy](https://github.com/grafana/alloy)
    - [hub.docker.com/r/grafana/alloy](https://hub.docker.com/r/grafana/alloy)
    - [github.com/grafana/helm-charts/tree/main/charts/alloy](https://github.com/grafana/helm-charts/tree/main/charts/alloy)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
