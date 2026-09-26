---
title: Cilium
description: >-
    Cilium is a networking, observability, and security solution with an eBPF-based dataplane.
icon: simple/cilium
---

<h1 align="center">Cilium</h1>

<figure markdown="span">
  ![Cilium](/images/logos/cilium.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A networking, observability, and security solution with an eBPF-based dataplane.</figcaption>
</figure>

<div align="center">
  <a href="https://hubble.alexlebens.dev/" class="md-button md-button--primary">Hubble Dashboard</a>
  <a href="https://hubble.alexlebens.dev" class="md-button md-button--app">Hubble</a>
</div>

</br>

## Notes

Core networking service connecting nodes and pods together. Provides a metal LoadBalancer service. Connected with Unifi via Border Gateway Protocol for dynamic and highly available addresses.

One of the most important apps in cluster. Any updates need special care to ensure success.

Long term goals include migrating the Ingress/Gateway from [Traefik](./traefik/) to Cilium.

## Deployed Resources

| Component              | Details                                                                  |
| ---------------------- | ------------------------------------------------------------------------ |
| **Compute (Requests)** | `100m` CPU / `10Mi` Memory                                               |
| **Connectivity**       | HTTPRoute via cilium-gateway (`*.alexlebens.dev, hubble.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.20.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cilium)
- **App Sources:**
    - [github.com/cilium/cilium](https://github.com/cilium/cilium)
    - [github.com/cilium/cilium/tree/main/install/kubernetes/cilium](https://github.com/cilium/cilium/tree/main/install/kubernetes/cilium)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
