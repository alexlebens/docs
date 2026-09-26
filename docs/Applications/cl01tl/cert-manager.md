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

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `1m` CPU / `40Mi` Memory          |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.21.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cert-manager)
- **App Sources:**
    - [github.com/cert-manager/cert-manager](https://github.com/cert-manager/cert-manager)
    - [github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager](https://github.com/cert-manager/cert-manager/tree/master/deploy/charts/cert-manager)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
