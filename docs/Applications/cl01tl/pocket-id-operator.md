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

<div align="center">
  <a href="https://auth.alexlebens.dev" class="md-button md-button--app">Auth</a>
</div>

</br>

## Notes

Pocket ID Operator is a Kubernetes operator deployed on the `cl01tl` cluster that declaratively provisions and manages [Pocket ID](https://github.com/pocket-id/pocket-id) instances, OIDC client applications, user accounts, and group access control via Kubernetes Custom Resources. Pocket ID provides a simple, modern OpenID Connect (OIDC) identity provider built around passkeys (WebAuthn) and passwordless authentication.

### Key Features

- **Declarative OIDC Management:** Automates OIDC client credential generation and synchronization across homelab applications using custom CRDs (`PocketIDOIDCClient` and `PocketIDInstance`).
- **Passkey-First Authentication:** Implements WebAuthn / FIDO2 passkey authentication as the primary login method, eliminating static passwords and complex credential recovery flows.
- **Role-Based Access Control:** Manages declarative user groups (`platform-admin`, `admin`, `user`) to govern single sign-on access to administrative interfaces and cluster dashboards.
- **PostgreSQL & Garage S3 Storage:** Persists identity records in a dedicated CloudNativePG database cluster and offloads user avatars and static assets to a dedicated Garage S3 bucket (`pocket-id-assets`) with tiered off-site replication.
- **Secure Dual-Path Connectivity:** Routes external authentication traffic through a Cloudflare Zero Trust tunnel (`cloudflared`) to `auth.alexlebens.dev` while exposing an in-cluster HTTPRoute via Traefik Gateway.
- **Transactional Notifications:** Integrated with the cluster postfix SMTP relay for sending verification emails, one-time access links, and API key expiration alerts.
- **Observability:** Monitored using Blackbox availability probes, Prometheus `ServiceMonitor` metrics scraping, and a dedicated Grafana dashboard.
- **High Availability:** Runs 2 leader-elected `pocket-id-operator` replicas and 2 `cloudflared` replicas (each protected by a `minAvailable: 1` `PodDisruptionBudget`), a 3-instance CloudNativePG cluster (`switchoverDelay: 30`), and Garage Tier B (`RF=3`). Because upstream Pocket ID enforces a single-writer database lock, `pocket-id-instance` remains a stateless `Recreate` singleton (`replicas: 1`) with fast 2s probes and `homelab.alexlebens.dev/ha-pre-evict: "true"` for ~3–5s pre-migration during planned worker upgrades/reboots.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `75m` CPU / `404Mi` Memory                                                               |
| **Storage Requested**  | 12Gi Total &mdash; `12Gi` (local-path)                                                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`auth.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                               |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                                        |

## Schedules & Backups

| Job Type                  | Schedule       |
| ------------------------- | -------------- |
| Postgres Backups          | `0 55 6 * * *` |
| S3 Backups (Backblaze B2) | `5 2 * * 5`    |
| S3 Backups (Raspberry Pi) | `35 2 * * 5`   |
| S3 Backups (Synology NAS) | `45 3 * * *`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.19.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pocket-id-operator)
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
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
