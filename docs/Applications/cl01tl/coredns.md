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

Upstream to [Blocky](./blocky/) for external DNS queries and also to the [Tailscale](./tailscale-operator/) DNS server for Tailnet access.

Deploys as part of the [Talos](./talos) upgrades, but managed by Helm chart for the above custom configuration.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `50m` CPU / `64Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.14.7`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/coredns)
- **App Sources:**
    - [github.com/coredns/coredns](https://github.com/coredns/coredns)
    - [hub.docker.com/r/coredns/coredns](https://hub.docker.com/r/coredns/coredns)
    - [github.com/coredns/helm/tree/master/charts/coredns](https://github.com/coredns/helm/tree/master/charts/coredns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
