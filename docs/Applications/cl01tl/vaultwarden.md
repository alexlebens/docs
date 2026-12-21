---
title: Vaultwarden
description: >-
    Unofficial Bitwarden compatible server written in Rust, formerly known as bitwarden_rs.
icon: simple/vaultwarden
---

<h1 align="center">Vaultwarden</h1>

<figure markdown="span">
  ![Vaultwarden](/images/logos/vaultwarden.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Vaultwarden](/images/logos/vaultwarden-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Passwords manager.</figcaption>
</figure>

<div align="center">
  <a href="https://passwords.alexlebens.dev/" class="md-button md-button--app">Passwords</a>
  <a href="https://passwords.alexlebens.dev" class="md-button md-button--app">Passwords</a>
</div>

</br>

## Notes

Vaultwarden is an alternative, lightweight Bitwarden-compatible password and secrets manager written in Rust. It synchronizes credentials, secure notes, TOTP tokens, and passkeys across desktop browsers and mobile clients.

### Key Features

- **Bitwarden Client Compatibility:** Integrates with official Bitwarden browser extensions, desktop applications, and mobile apps.
- **Single Sign-On (SSO):** Authenticates via native OpenID Connect (OIDC) against Pocket ID with PKCE, email matching, Trusted Device Encryption (`SSO_TRUSTED_DEVICE_ENCRYPTION`), and forced passkey re-authentication (`requiresReauthentication`). Direct master-password break-glass logins disable 2FA remembering (`DISABLE_2FA_REMEMBER`).
- **PostgreSQL Database Backend:** Persists vaults to CloudNativePG PostgreSQL 18 with automated daily S3 backups.
- **Dual Ingress Connectivity:** Exposed through Traefik Gateway (`passwords.alexlebens.dev`) and Cloudflare Tunnels (`cloudflared`, 2 replicas with `minAvailable: 1` `PodDisruptionBudget`).
- **High Availability:** Runs as a `Recreate` singleton on `ceph-block` RWO storage with `homelab.alexlebens.dev/ha-pre-evict: "true"`, `tolerationSeconds: 30`, tuned 2s readiness/startup probes, and a 3-instance CloudNativePG cluster (`switchoverDelay: 30`).

## Deployed Resources

| Component              | Details                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `40m` CPU / `188Mi` Memory                                                                    |
| **Storage Requested**  | 17Gi Total &mdash; `5Gi` (ceph-block), `12Gi` (local-path)                                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`passwords.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                                                    |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                          |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                |

## Schedules & Backups

| Job Type         | Schedule      |
| ---------------- | ------------- |
| Postgres Backups | `0 0 8 * * *` |
| VolSync Backups  | `10 10 * * 5` |
| VolSync Backups  | `10 11 * * 5` |
| VolSync Backups  | `35 12 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.37.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/vaultwarden)
- **App Sources:**
    - [github.com/dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden)
    - [github.com/dani-garcia/vaultwarden/pkgs/container/vaultwarden](https://github.com/dani-garcia/vaultwarden/pkgs/container/vaultwarden)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
