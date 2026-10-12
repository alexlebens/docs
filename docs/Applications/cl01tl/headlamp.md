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
  <a href="https://headlamp.alexlebens.dev" class="md-button md-button--app">Headlamp</a>
</div>

</br>

## Notes

I also use the desktop app which is identical. Logs in with OIDC configured on Talos. Role-based access uses a customized `platform-admin` ClusterRole granting full administrative control over cluster workloads, namespaces, and operators while preventing node deletion.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `80Mi` Memory                                  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`headlamp.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                      |
| **Observability**      | Blackbox Probe                                            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.45.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/headlamp)
- **App Sources:**
    - [github.com/headlamp-k8s/headlamp](https://github.com/headlamp-k8s/headlamp)
    - [github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp](https://github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
