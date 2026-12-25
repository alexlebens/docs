---
title: Traefik
description: >-
    Traefik (pronounced traffic) is a modern HTTP reverse proxy and load balancer that makes deploying microservices easy.
icon: simple/traefikproxy
---

<h1 align="center">Traefik</h1>

<figure markdown="span">
  ![Traefik](/images/logos/traefik.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A modern HTTP reverse proxy and load balancer that makes deploying microservices easy.</figcaption>
</figure>

</br>

## Notes

Traefik acts as the primary ingress controller and Gateway API implementation for `cl02tl`, routing inbound traffic to `cl02tl` services via BGP LoadBalancer IP `10.237.0.30` and managing TLS termination.

### Key Features

- **Kubernetes Gateway API & CRDs:** Installs Gateway API CRDs via `traefik-crds` (`gatewayAPI: true`, also required by [Cert Manager](./cert-manager.md)) and serves `Gateway/traefik-gateway` for `HTTPRoute` resources across namespaces.
- **TLS Termination & Cert-Manager:** Provisions wildcard `*.alexlebens.dev` TLS certificates via `ClusterIssuer/letsencrypt-issuer`, with a default `TLSOption` enforcing TLS 1.3 (`VersionTLS13`) and prioritizing post-quantum hybrid key exchange (`X25519MLKEM768`, `CurveP384`).
- **HTTP/3 & Modern Protocols:** Configured with HTTP/3 support and trusted proxy header forwarding.
- **Hub-Spoke GitOps:** Automatically picked up by `application-set-cl02tl` into the `traefik` namespace. `serviceMonitor.enabled` and `prometheusRule.enabled` are currently `false` until cross-cluster observability is rolled out.

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `170Mi` Memory                                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`traefik-cl02tl.alexlebens.dev`) |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v3.8.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/traefik)
- **App Sources:**
    - [github.com/traefik/traefik](https://github.com/traefik/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik](https://github.com/traefik/traefik-helm-chart/tree/master/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik-crds](https://github.com/traefik/traefik-helm-chart/tree/master/traefik-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
