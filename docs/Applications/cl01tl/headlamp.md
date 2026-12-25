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
  <a href="https://cl01tl.headlamp.alexlebens.dev" class="md-button md-button--app">Cl01Tl</a>
  <a href="https://headlamp.alexlebens.dev" class="md-button md-button--app">Headlamp</a>
</div>

</br>

## Notes

Headlamp is an extensible Kubernetes web UI and dashboard providing full cluster visualization and administrative controls across workloads, namespaces, and custom resources. Also used via the desktop app with identical configuration.

Logs in with OIDC configured on Talos. Role-based access uses a customized `platform-admin` ClusterRole granting full administrative control over cluster workloads, namespaces, and operators while preventing node deletion. Accessible at both `headlamp.alexlebens.dev` and `cl01tl.headlamp.alexlebens.dev` (via the `*.headlamp.alexlebens.dev` Gateway listener on `traefik-gateway`).

### Key Features

- **Cluster Visualization & Management:** Comprehensive views of Pods, Deployments, StatefulSets, CRDs, Helm releases, and node statuses with live streaming logs and terminal exec.
- **Plugin Ecosystem:** Built-in plugins manager running cert-manager, External Secrets Operator, and AI Assistant plugins for first-class dashboard introspection of certificates, secret synchronization, and LLM-assisted cluster operations.
- **OIDC Authentication & SSO:** Native OIDC integration via Pocket ID passing ID tokens directly to the Talos Kubernetes API server.
- **RBAC Governance:** Granular access controls mapping authenticated `platform-admin` users to scoped ClusterRoles that permit workload management while restricting destructive node-level operations.
- **Hardened Deployment:** Deployed with a read-only root filesystem, dropped capabilities (`drop: [ALL]`), non-root execution (UID/GID `1000`), and a default RuntimeDefault seccomp profile.
- **Observability:** Synthetic uptime monitoring via internal (`http://headlamp.headlamp:80`) and external (`https://headlamp.alexlebens.dev`) Blackbox probes.

## Deployed Resources

| Component              | Details                                                                                     |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `100Mi` Memory                                                                  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`headlamp.alexlebens.dev`, `cl01tl.headlamp.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                        |
| **Observability**      | Blackbox Probe                                                                              |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v0.47.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/headlamp)
- **App Sources:**
    - [github.com/headlamp-k8s/headlamp](https://github.com/headlamp-k8s/headlamp)
    - [github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp](https://github.com/headlamp-k8s/headlamp/tree/main/charts/headlamp)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
