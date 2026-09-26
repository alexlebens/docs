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

Manages the main subnet router, provides inter workload connections, allows access to the tailnet from inside the cluster, among other features.

Very useful and free service that, like Cloudflare, makes the homelab available outside the LAN.

## Deployed Resources

| Component         | Details           |
| ----------------- | ----------------- |
| **Observability** | Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.102.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/tailscale-operator)
- **App Sources:**
    - [github.com/tailscale/tailscale](https://github.com/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/tailscale](https://hub.docker.com/r/tailscale/tailscale)
    - [hub.docker.com/r/tailscale/k8s-operator](https://hub.docker.com/r/tailscale/k8s-operator)
    - [hub.docker.com/r/tailscale/k8s-nameserver](https://hub.docker.com/r/tailscale/k8s-nameserver)
    - [github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart](https://github.com/tailscale/tailscale/tree/main/cmd/k8s-operator/deploy/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
