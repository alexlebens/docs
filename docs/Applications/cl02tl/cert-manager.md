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

</br>

## Notes

Manages TLS certificates inside the `cl02tl` Kubernetes cluster using Let's Encrypt ACME v2 and Cloudflare DNS-01 validation.

### Key Features

- **Core Controllers:** Runs the main `cert-manager` controller, `cainjector`, and admission `webhook`.
- **ACME DNS-01 Solver:** Uses Let's Encrypt ACME v2 production directory with Cloudflare DNS-01 challenge solving, allowing automated issuance and renewal without opening inbound HTTP ports.
- **Secrets Management:** Cloudflare DNS API tokens are synced from `cl01tl`'s [OpenBao](../cl01tl/openbao.md) via `ExternalSecret/cloudflare-api-token` (`secret/cloudflare/cl02tl-issuer-certificate`) and consumed by `ClusterIssuer/letsencrypt-issuer`.
- **Split-Brain DNS Bypass:** Enforces recursive upstream nameservers (`1.1.1.1:53`, `8.8.8.8:53`) for DNS-01 propagation checks.
- **Gateway API Integration:** Native Gateway API support enabled (`gatewayAPI.enabled: true`) for Traefik Gateway listeners and `HTTPRoute` resources.
- **Hub-Spoke GitOps:** Automatically picked up by `application-set-cl02tl` into the `cert-manager` namespace. `servicemonitor.enabled` is currently `false` until cross-cluster observability is rolled out.

## Deployed Resources

| Component              | Details                    |
| ---------------------- | -------------------------- |
| **Compute (Requests)** | `20m` CPU / `320Mi` Memory |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v1.22.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/cert-manager)
- **App Sources:**
    - [github.com/cert-manager/cert-manager](https://github.com/cert-manager/cert-manager)
    - [quay.io/repository/jetstack/cert-manager-controller](https://quay.io/repository/jetstack/cert-manager-controller)
    - [github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager](https://github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
