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

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyfvna001kwe?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Traefik acts as the primary ingress controller and Gateway API implementation for `cl01tl`, routing inbound traffic to homelab services and managing TLS termination.

### Key Features

- **Kubernetes Gateway API:** Serves as the `Gateway` (`traefik-gateway`) matching and routing `HTTPRoute` resources across namespaces.
- **TLS Termination & Cert-Manager:** Automatically provisions wildcard and domain TLS certificates via Let's Encrypt DNS-01 ACME challenges, with a default `TLSOption` enforcing TLS 1.3 (`VersionTLS13`) and prioritizing post-quantum hybrid key exchange (`X25519MLKEM768`, `CurveP384`).
- **HTTP/3 & Modern Protocols:** Configured with HTTP/3 support and trusted proxy header forwarding.
- **Observability:** Metrics collected via Prometheus `ServiceMonitor` with traffic and latency visualization dashboards in Grafana.

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `170Mi` Memory                                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`traefik-cl01tl.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard               |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.8.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/traefik)
- **App Sources:**
    - [github.com/traefik/traefik](https://github.com/traefik/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik](https://github.com/traefik/traefik-helm-chart/tree/master/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik-crds](https://github.com/traefik/traefik-helm-chart/tree/master/traefik-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
