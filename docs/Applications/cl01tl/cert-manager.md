---
title: Cert Manager
description: >-
    Cert Manager adds certificates and certificate issuers as resource types in Kubernetes clusters, and simplifies the process of obtaining, renewing and using those certificates.
icon: material/certificate
---

<h1 align="center">Cert Manager</h1>

<figure markdown="span">
  ![Cert Manager](/images/logos/cert-manager.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Adds certificates and certificate issuers as resource types in Kubernetes clusters, and simplifies the process of obtaining, renewing and using those certificates.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyc3f2n5jb4c?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Manages certificates inside the Kubernetes cluster. Configured to issue certs from my Cloudflare domains.

Commonly used automatic background service used by other services.

### Key Architecture & Features

- **Core Controllers:** Runs the main `cert-manager` controller (certificate lifecycle and renewal orchestration), `cainjector` (injecting CA bundles into webhooks and CRDs), and admission `webhook` (CRD validation and mutation).
- **ACME DNS-01 Solver:** Uses Let's Encrypt ACME v2 production directory with Cloudflare DNS-01 challenge solving, allowing automated issuance and renewal for both internal and external cluster hostnames without opening inbound HTTP ports.
- **Secrets Management:** Cloudflare DNS API tokens are dynamically synced from [OpenBao](./openbao) via an `ExternalSecret` and consumed by the cluster-wide `ClusterIssuer`.
- **Split-Brain DNS Bypass:** Enforces recursive upstream nameservers (`1.1.1.1:53`, `8.8.8.8:53`) for DNS-01 propagation checks to prevent local DNS resolver caches from prematurely failing ACME challenges.
- **Gateway API Integration:** Native Gateway API support enabled (`gatewayAPI.enabled`), allowing certificates to attach directly to Gateway listeners and HTTPRoutes.
- **Proactive Observability:** Scraped via `ServiceMonitor` with automated `PrometheusRule` alerts for certs expiring within 21 days, unready states, and ACME rate limits, backed by a dedicated Grafana dashboard.

## Deployed Resources

| Component              | Details                                           |
| ---------------------- | ------------------------------------------------- |
| **Compute (Requests)** | `4m` CPU / `130Mi` Memory                         |
| **Observability**      | ServiceMonitor, PrometheusRule, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.21.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cert-manager)
- **App Sources:**
    - [github.com/cert-manager/cert-manager](https://github.com/cert-manager/cert-manager)
    - [quay.io/repository/jetstack/cert-manager-controller](https://quay.io/repository/jetstack/cert-manager-controller)
    - [github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager](https://github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
