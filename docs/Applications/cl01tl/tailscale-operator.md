---
title: Tailscale Operator
description: >-
    The easiest, most secure way to use WireGuard and 2FA.
icon: simple/tailscale
---

<h1 align="center">Tailscale Operator</h1>

<figure markdown="span">
  ![Tailscale Operator](/images/logos/tailscale.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Tailscale Operator](/images/logos/tailscale-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Operator to manage Tailscale inside the cluster.</figcaption>
</figure>

<div align="center">
  <a href="https://login.tailscale.com/admin/machines" class="md-button md-button--primary">Tailscale Admin</a>
</div>

</br>

## Notes

The Tailscale Kubernetes Operator automates WireGuard-based mesh networking between the `cl01tl` cluster and the wider homelab tailnet. It handles ingress/egress proxying, HA subnet routing, and MagicDNS resolution for in-cluster workloads.

### Key Features

- **High-Availability Subnet Router:** Deploys a redundant 2-replica `Connector` (`subnet-router-local`) advertising LAN, cluster VLAN, and BGP LoadBalancer CIDRs (`192.168.1.0/24`, `10.230.0.0/24`, `10.232.0.0/22`, `10.234.0.0/24`, `10.236.0.0/24`, `10.237.0.0/24`, `10.238.0.0/24`, `10.240.0.0/24`) to all tailnet nodes, paired with [`cl02tl`'s `Connector`](../cl02tl/tailscale-operator.md) for cross-cluster HA failover.
- **Cluster MagicDNS Integration (`DNSConfig`):** Runs an in-cluster nameserver (`tailscale/k8s-nameserver`) with a dedicated static ClusterIP (`10.97.20.219`) allowing pods to resolve `.boreal-beaufort.ts.net` MagicDNS hostnames directly.
- **Standardized ProxyClass Configuration:** Defines a cluster-wide `default` `ProxyClass` enforcing `RuntimeDefault` seccomp profiles, resource requests, and automated Prometheus metric scraping via `ServiceMonitor`.
- **Remote Host Tailnet Egress:** Automatically provisions `ExternalName` and proxy endpoints for off-cluster nodes, including monitoring agents (`alloy-ps10rp`, `node-exporter-ps10rp`, `blackbox-exporter-ps10rp`), LLM servers (`llama-server-pd05wd`, `forge-pd05wd`), and remote services (`gitea-ps10rp`, `home-ps10rp`).
- **S3 Ingress Gateway for Tier C (PiBox):** Proxies traffic across Tailscale to off-cluster Garage S3 storage on `ps10rp`, exposing public endpoints via Traefik Gateway:
    - **S3 API:** `https://c.s3.alexlebens.dev` and `*.c.s3.alexlebens.dev` &rarr; forwarded to `garage-ps10rp-backend:3900`
    - **Garage Web UI:** `https://c-ui.s3.alexlebens.dev` &rarr; forwarded to `garage-ui-ps10rp-backend:8080` (integrated into Homepage under _Storage_).

## Deployed Resources

| Component              | Details                                                                                              |
| ---------------------- | ---------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `50Mi` Memory                                                                             |
| **Connectivity**       | HTTPRoute via traefik-gateway (`*.c.s3.alexlebens.dev, c-ui.s3.alexlebens.dev, c.s3.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, Grafana Dashboard                                                                    |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.106.6`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tailscale-operator)
- **App Sources:**
    - [github.com/tailscale/tailscale](https://github.com/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/tailscale](https://hub.docker.com/r/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/k8s-operator](https://hub.docker.com/r/tailscale/k8s-operator)
    - [hub.docker.com/r/tailscale/k8s-nameserver](https://hub.docker.com/r/tailscale/k8s-nameserver)
    - [github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart](https://github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
