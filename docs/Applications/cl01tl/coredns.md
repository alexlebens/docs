---
title: CoreDNS
description: >-
    CoreDNS is a DNS server/forwarder, written in Go, that chains plugins.
icon: material/dns
---

<h1 align="center">CoreDNS</h1>

<figure markdown="span">
  ![CoreDNS](/images/logos/coredns.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A DNS server/forwarder, written in Go, that chains plugins.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyemr3aldz4e?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

The in-cluster DNS server for the `cl01tl` Talos Kubernetes cluster, handling `cluster.local` resolution for pod and service discovery. Managed via Helm for custom zone configuration beyond what the default Talos-bundled CoreDNS provides.

### Key Features

- **Three-Zone Server Configuration:** Runs three server blocks on port 53: a default catch-all zone (`.`) for general Kubernetes DNS with kubernetes, cache, loop, and loadbalance plugins; an `alexlebens.dev` zone forwarded to [Blocky](./blocky.md) / PowerDNS (`10.111.232.172`) for internal cluster service names managed by [External-DNS](./external-dns.md); and a `ts.net` zone forwarded to the [Tailscale operator](./tailscale-operator.md) DNS server (`10.97.20.219`) for Tailnet hostname resolution.
- **High-Availability Deployment:** Runs 3 replicas spread across nodes (`topologySpreadConstraints` with `maxSkew: 1` and `DoNotSchedule`), protected by a `minAvailable: 2` `PodDisruptionBudget`, `system-cluster-critical` priority class, and tolerations for both control-plane and uninitialized cloud-provider nodes, ensuring DNS remains available during node upgrades and cluster recovery.
- **Fixed ClusterIP:** Bound to `10.96.0.10` with service name `kube-dns`, matching the Talos cluster's well-known DNS address so all pods resolve without reconfiguration.
- **Observability:** Exposes Prometheus metrics on `:9153` via a `ServiceMonitor` in the `kube-system` namespace, with a dedicated Grafana dashboard for query latency and error rates.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `50m` CPU / `40Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.15.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/coredns)
- **App Sources:**
    - [github.com/coredns/coredns](https://github.com/coredns/coredns)
    - [hub.docker.com/r/coredns/coredns](https://hub.docker.com/r/coredns/coredns)
    - [github.com/coredns/helm/tree/master/charts/coredns](https://github.com/coredns/helm/tree/master/charts/coredns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
