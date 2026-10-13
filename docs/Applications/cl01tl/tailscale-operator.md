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

Manages the main subnet router, provides inter-workload connections, and facilitates bidirectional connectivity between the Kubernetes cluster and tailnet nodes.

### Remote Tailnet Egress & S3 Ingress Routing

The operator provisions cluster `ExternalName` and proxy backend services mapping to remote Tailscale endpoints across homelab hosts:

- **Garage Tier C (`ps10rp`)**: Proxies inbound Tailscale traffic to `garage-ps10rp` (port `3900`) and `garage-ui-ps10rp` (port `8080`) on the PiBox host (`ps10rp`).
- **Cluster Gateway Ingress**: Routes public/cluster HTTPRoute ingress traffic through `traefik-gateway` directly to Tier C backends:
    - **S3 API Endpoint**: `https://c.s3.alexlebens.dev` and `*.c.s3.alexlebens.dev` &rarr; forwarded to `garage-ps10rp-backend:3900`
    - **Garage Web UI**: `https://c-ui.s3.alexlebens.dev` &rarr; forwarded to `garage-ui-ps10rp-backend:8080`
- **Additional Tailnet Backends**: Exposes external services including `gitea-ps10rp`, `home-ps10rp`, `node-exporter-ps10rp`, `blackbox-exporter-ps10rp`, `alloy-ps10rp`, `ollama-pd05wd`, and `forge-pd05wd`.

## Deployed Resources

| Component         | Details                                                                                                  |
| ----------------- | -------------------------------------------------------------------------------------------------------- |
| **Connectivity**  | HTTPRoute via traefik-gateway (`*.c.s3.alexlebens.dev`, `c.s3.alexlebens.dev`, `c-ui.s3.alexlebens.dev`) |
| **Observability** | Blackbox Probe, Grafana Dashboard                                                                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.102.5`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tailscale-operator)
- **App Sources:**
    - [github.com/tailscale/tailscale](https://github.com/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/tailscale](https://hub.docker.com/r/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/k8s-operator](https://hub.docker.com/r/tailscale/k8s-operator)
    - [hub.docker.com/r/tailscale/k8s-nameserver](https://hub.docker.com/r/tailscale/k8s-nameserver)
    - [github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart](https://github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
