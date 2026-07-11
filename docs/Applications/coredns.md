---
title: CoreDNS
description: >-
    CoreDNS is a DNS server/forwarder, written in Go, that chains plugins.
icon: material/dns
---

<h1 align="center">CoreDNS</h1>

<figure markdown="span">
  ![CoreDNS](../images/logos/coredns.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A DNS server/forwarder, written in Go, that chains plugins.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/dfoyemr3aldz4e?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Upstream to [Blocky](./blocky/) for external DNS queries and also to the [Tailscale](./tailscale-operator/) DNS server for Tailnet access.

Deploys as part of the [Talos](./talos) upgrades, but managed by Helm chart for the above custom configuration.

## Sources

- **Version:** `v1.14.6`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/coredns)
- **App Sources:**
    - [github.com/coredns/coredns](https://github.com/coredns/coredns)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fcoredns%2Fcoredns](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fcoredns%2Fcoredns)
    - [github.com/coredns/helm](https://github.com/coredns/helm)
