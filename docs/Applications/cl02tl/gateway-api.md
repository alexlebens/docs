---
title: Gateway API
description: >-
    Kubernetes Gateway API CRDs and safe-upgrades admission policies for cl02tl.
icon: simple/kubernetes
---

<h1 align="center">Gateway API</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Official Kubernetes Gateway API CRDs (<code>v1.7.0</code>, standard channel) managed independently from ingress controllers.</figcaption>
</figure>

</br>

## Notes

Deploys the official Kubernetes Gateway API CRDs (`v1.7.0`, standard channel) and `safe-upgrades` admission policies onto `cl02tl` via the reusable [`gateway-api`](../../Helm%20Charts/gateway-api.md) chart in `helm-charts`.

Decoupling Gateway API CRDs from `traefik-crds` allows [Traefik](./traefik.md), [Cert Manager](./cert-manager.md), and other controllers to rely on a single, consistent CRD version without lagging behind controller chart bundles.

## Deployed Resources

| Component   | Details                                                                           |
| ----------- | --------------------------------------------------------------------------------- |
| **Channel** | `standard` (`v1.7.0` — 10 CRDs including `v1.TCPRoute` + 2 `safe-upgrades` rules) |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `Unknown`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/gateway-api)
- **App Sources:**
    - [github.com/kubernetes-sigs/gateway-api](https://github.com/kubernetes-sigs/gateway-api)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/gateway-api](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/gateway-api)
