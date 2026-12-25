---
title: Tailscale Operator
description: >-
    Minimal Tailscale Kubernetes Operator on cl02tl for exposing selected cluster services on the tailnet.
icon: simple/tailscale
---

<h1 align="center">Tailscale Operator</h1>

<figure markdown="span">
  ![Tailscale Operator](/images/logos/tailscale.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Tailscale Operator](/images/logos/tailscale-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Minimal operator to expose selected <code>cl02tl</code> services on the Tailscale tailnet.</figcaption>
</figure>

<div align="center">
  <a href="https://login.tailscale.com/admin/machines" class="md-button md-button--primary">Tailscale Admin</a>
</div>

</br>

## Notes

A minimal Tailscale Kubernetes Operator (`tailscale-operator-cl02tl`) runs on `cl02tl` to expose selected cluster services — starting with [Blocky](./blocky.md) (`blocky-cl02tl`) — directly onto the tailnet and provide cross-cluster HA subnet routing alongside [`cl01tl`'s Tailscale Operator](../cl01tl/tailscale-operator.md). Cluster MagicDNS (`DNSConfig`) remains owned by `cl01tl`.

### Key Features

- **Minimal Footprint:** Runs only the operator, proxy pods (`tailscale-operator-cl02tl`), and a 2-replica subnet-router `Connector`, omitting `DNSConfig` and external egress `Service`s managed by `cl01tl`.
- **Cross-Cluster HA Subnet Router:** Deploys a 2-replica `Connector` (`subnet-router-local`, `hostnamePrefix: subnet-router-local-cl02tl-`) advertising the same LAN, cluster VLAN, and BGP LoadBalancer CIDRs as `cl01tl` (`192.168.1.0/24`, `10.230.0.0/24`, `10.232.0.0/22`, `10.234.0.0/24`, `10.236.0.0/24`, `10.237.0.0/24`, `10.238.0.0/24`, `10.240.0.0/24`) so tailnet subnet routing stays online during `cl01tl` maintenance.
- **OpenBao OAuth Credentials:** Syncs `client_id` and `client_secret` via `ExternalSecret/operator-oauth` from [OpenBao](../cl01tl/openbao.md) (`/cl02tl/tailscale/credentials/k8s-operator`) under `cl02tl`'s existing `secret/data/cl02tl/*` policy.
- **Standardized `ProxyClass` Definitions:** Provides `ProxyClass/default` (enforcing `RuntimeDefault` seccomp, `2m`/`30Mi` resource requests, and Prometheus `ServiceMonitor` metrics scraped by [Alloy](./alloy.md)) and `ProxyClass/no-metrics`.
- **Secondary DNS Endpoint:** Exposes `cl02tl` [Blocky](./blocky.md) (`blocky-dns-external`) as `blocky-cl02tl` on the tailnet.

## Deployed Resources

| Component              | Details                                                                           |
| ---------------------- | --------------------------------------------------------------------------------- |
| **Compute (Requests)** | `5m` CPU / `50Mi` Memory (operator); `2m` CPU / `30Mi` Memory per proxy           |
| **Secrets**            | `ExternalSecret/operator-oauth` (`/cl02tl/tailscale/credentials/k8s-operator`)    |
| **Observability**      | `ServiceMonitor` (via `ProxyClass/default`)                                       |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v1.106.6`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/tailscale-operator)
- **App Sources:**
    - [github.com/tailscale/tailscale](https://github.com/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/tailscale](https://hub.docker.com/r/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/k8s-operator](https://hub.docker.com/r/tailscale/k8s-operator)
    - [github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart](https://github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
