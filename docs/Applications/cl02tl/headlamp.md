---
title: Headlamp
description: >-
    Headlamp is an easy-to-use and extensible Kubernetes web UI and was created to blend the traditional feature set of other web UIs/dashboards with added functionality.
icon: material/remote-desktop
---

<h1 align="center">Headlamp</h1>

<figure markdown="span">
  ![Headlamp](/images/logos/headlamp.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Headlamp](/images/logos/headlamp-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An easy-to-use and extensible Kubernetes web UI and was created to blend the traditional feature set of other web UIs/dashboards with added functionality.</figcaption>
</figure>

<div align="center">
  <a href="https://cl02tl.headlamp.alexlebens.dev" class="md-button md-button--app">Headlamp (cl02tl)</a>
</div>

</br>

## Notes

Headlamp runs standalone (`inCluster: true`) on `cl02tl` as an out-of-band Kubernetes web UI if `cl01tl` ingress is unavailable.

Authenticates via OIDC through `cl01tl`'s [Pocket ID](../cl01tl/pocket-id-operator.md) using the dedicated `cl02tl` client (`62251E43-9B83-47FA-B069-A060B00CC382`), which matches `cl02tl`'s Talos `KubeAuthenticationConfig` JWT audience. A `headlamp-admin` `ServiceAccount` is also provisioned for break-glass token login if `cl01tl` or Pocket ID is unreachable.

### Key Features

- **Standalone Out-of-Band Access:** Runs directly on `cl02tl` (`cl02tl.headlamp.alexlebens.dev`) independent of `cl01tl`'s ingress path, sharing the `*.headlamp.alexlebens.dev` wildcard TLS certificate via [Traefik](./traefik.md) (`traefik-gateway`).
- **Cluster Visualization & Management:** Comprehensive views of Pods, Deployments, StatefulSets, CRDs, Helm releases, and node statuses with live streaming logs and terminal exec.
- **Plugin Ecosystem:** Built-in plugins manager running cert-manager, External Secrets Operator, and AI Assistant plugins.
- **OIDC Authentication & SSO:** Generic `Kubernetes (cl02tl)` Pocket ID client registered in `cl01tl`'s `pocket-id-operator` with credentials synced from OpenBao (`/cl02tl/pocket-id/oidc/kubernetes`) via [External Secrets](./external-secrets.md).
- **RBAC Governance:** Maps authenticated `platform-admin` users (`oidc:platform-admin`) and the `headlamp-admin` break-glass `ServiceAccount` to the `platform-admin` `ClusterRole` (full workload management, excluding node deletion).
- **Temporary DNS:** Currently served by a temporary `DNSEndpoint` record in `cl01tl`'s `external-dns` pointing `cl02tl.headlamp.alexlebens.dev` to `10.237.0.30` until `cl02tl`'s `external-dns` is deployed.
- **Hardened Deployment:** Deployed with a read-only root filesystem, dropped capabilities (`drop: [ALL]`), non-root execution, and a `RuntimeDefault` seccomp profile.

## Deployed Resources

| Component              | Details                                                               |
| ---------------------- | --------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `100Mi` Memory                                            |
| **Connectivity**       | HTTPRoute via traefik-gateway (`cl02tl.headlamp.alexlebens.dev`)      |
| **Authentication**     | Pocket ID (OIDC SSO, `cl02tl` client) + break-glass `headlamp-admin`  |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.47.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/headlamp)
- **App Sources:**
    - [github.com/headlamp-k8s/headlamp](https://github.com/headlamp-k8s/headlamp)
    - [github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp](https://github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
