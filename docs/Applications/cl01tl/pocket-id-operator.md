---
title: Pocket ID Operator
description: >-
    A Kubernetes operator to declaratively manage Pocket ID, a lightweight OIDC provider using passkeys for authentication.
icon: material/account-key
---

<h1 align="center">Pocket ID Operator</h1>

<figure markdown="span">
  ![Pocket ID Operator](/images/logos/auth.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes operator to declaratively manage Pocket ID, a lightweight OIDC provider using passkeys for authentication.</figcaption>
</figure>

</br>

## Notes

Declaratively manages Pocket ID instances and OIDC client credentials using Kubernetes Custom Resources.

Provides a simple, lightweight OpenID Connect (OIDC) authentication back end powered by passkeys / WebAuthn. Backed by [PostgreSQL](./cloudnative-pg.md) for data storage and [Garage](./garage-b.md) for S3 object storage.

Oh, so much better for what I need over Authentik. Very lightweight and managed entirely by CRDs in each Chart.

## Deployed Resources

| Component              | Details                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `11m` CPU / `84Mi` Memory                                                                                    |
| **Connectivity**       | Cloudflare Tunnel (`cloudflared`)                                                                            |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                                   |
| **Object Storage**     | Dedicated in-cluster Garage S3 ([`garage-b`](garage-b.md) `b.s3.alexlebens.dev`) with multi-tier replication |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                                            |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Pocket-id-operator Tasks  | `0 35 6 * * *` |
| S3 Backups (Synology NAS) | `45 3 * * *`   |
| S3 Backups (Raspberry Pi) | `35 2 * * 5`   |
| S3 Backups (Backblaze B2) | `5 2 * * 5`    |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.18.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pocket-id-operator)
- **App Sources:**
    - [github.com/pocket-id/pocket-id](https://github.com/pocket-id/pocket-id)
    - [github.com/aclerici38/pocket-id-operator](https://github.com/aclerici38/pocket-id-operator)
    - [github.com/pocket-id/pocket-id/pkgs/container/pocket-id](https://github.com/pocket-id/pocket-id/pkgs/container/pocket-id)
    - [github.com/aclerici38/pocket-id-operator/tree/main/charts/pocket-id-operator](https://github.com/aclerici38/pocket-id-operator/tree/main/charts/pocket-id-operator)
    - [github.com/aclerici38/pocket-id-operator/tree/main/charts/pocket-id-instance](https://github.com/aclerici38/pocket-id-operator/tree/main/charts/pocket-id-instance)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
