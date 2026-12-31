---
title: Argo CD
description: >-
    Argo CD is a declarative, GitOps continuous delivery tool for Kubernetes.
icon: simple/argo
---

<h1 align="center">ArgoCD</h1>

<figure markdown="span">
  ![ArgoCD](/images/logos/argo-cd.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A declarative, GitOps continuous delivery tool for Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoybxdr3asxsc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://argocd.alexlebens.dev" class="md-button md-button--app">Argocd</a>
</div>

</br>

## Notes

The core declarative GitOps engine for the Kubernetes cluster, driving all application deployments and state synchronization.

### GitOps Architecture

- **Deployment Pipeline**: Helm charts in the `infrastructure` repository (`main` branch) are rendered into raw Kubernetes manifests on the `manifests` branch by [Kargo](./kargo/) promotions (see [GitLab](./gitlab/) for the forge and CI).
- **Application Discovery**: A root `application-set-cl01tl` automatically monitors `clusters/cl01tl/manifests/*`, dynamically generating Argo CD Applications for each directory.
- **Core Bootstrapping**: Core cluster services (`stack-cl01tl`, `cilium`, `coredns`, and `metrics-server`) are managed as static `Application` manifests with automated sync, retry backoff, and pruning.
- **Reconciliation Throttling**: Periodic refreshes run on a `3600s` interval with `900s` jitter, while controller concurrency is capped (`5` status processors, `3` operation processors, `5` kubectl parallelism, and `5` Kubernetes client retries) to prevent API server saturation during mass reconciliation.
- **GitLab Webhook**: A Push Events webhook from GitLab (`https://argocd.alexlebens.dev/api/webhook`) triggers immediate refresh of `kargo-projects` and manual-sync apps, authenticated via `webhook.gitlab.secret` merged into `argocd-secret` by `ExternalSecret/argocd-gitlab-webhook-secret`.
- **Operational Dashboard**: Also used alongside [Headlamp](./headlamp/) for day-to-day cluster workload visibility, live log streaming, and pod restarts.

### Authentication & RBAC

- **Single Sign-On**: Integrated with [Pocket ID](./pocket-id-operator/) via Dex (`auth.alexlebens.dev`) using OIDC, automatically granting `admin` access to the `platform-admin` user group; the built-in local `admin` account is disabled (`admin.enabled: false`).
- **Service Accounts**: Configured with dedicated API tokens for automated workflows:
    - [GitLab](./gitlab/): Uses `role:ci-diff` to inspect and sync application diffs during GitLab CI pipelines (the former `gitea` account, role binding, and `repo-gitea-https` repository secret have been removed).
    - [Homepage](./homepage/): Uses `role:readonly` to power cluster status and deployment metrics on the dashboard.
    - [LibreChat](./librechat/): Connects via the companion `argocd-mcp` (Model Context Protocol) service using dedicated API and MCP auth tokens.
    - [Pipedash](./pipedash/): Uses `role:ci-diff` and `role:readonly` to monitor application sync statuses, inspect resource trees, and trigger syncs from the unified CI/CD dashboard.

### High Availability & Caching

- **HA Topology**: Runs 2 replicas spread across worker nodes (`topologySpreadConstraints` with `maxSkew: 1` and `DoNotSchedule`) and `minAvailable: 1` `PodDisruptionBudget`s across `server`, `repoServer`, `dex`, and `applicationSet`. The singleton `argocd-application-controller` is labeled `homelab.alexlebens.dev/ha-pre-evict: "true"` for automated pre-migration during worker upgrades/reboots.
- **Valkey Caching**: Employs an HA external Valkey cluster (`3` Valkey replicas + `3` Sentinels + `2` HAProxy pods, all spread across nodes with PDBs), with Argo CD connecting via `argocd-valkey-haproxy.argocd:6379` for automatic primary failover.

### Notifications & Alerting

- **ntfy Integration**: Built-in notifications controller dispatches real-time webhooks to [ntfy](./ntfy/) on the `argocd` topic.
- **Triggers**: Subscribed to 8 application lifecycle events: `on-created`, `on-deleted`, `on-deployed`, `on-health-degraded`, `on-sync-failed`, `on-sync-running`, `on-sync-status-unknown`, and `on-sync-succeeded`.
- **Deep Links**: Notification payloads include direct click URLs back to the affected application in the Argo CD UI.
- **Prometheus Rules**: Emits Prometheus alert rules for critical failures (`ArgoAppMissing` if no apps report for 15m), drift warning (`ArgoAppNotSynced` if un-synchronized for over 12h), and application condition warnings (`ArgoAppConditionWarning` if `RepeatedResourceWarning`, `OrphanedResourceWarning`, `SharedResourceWarning`, `SyncError`, or `InvalidSpecError` is active for over 15m).

### Observability & Health Checks

- **Metrics**: ServiceMonitors scrape all components (application controller, repo-server, API server, applicationset controller, notifications, dex, and valkey).
- **Custom Health Checks**: Includes custom Lua health scripts for Grafana Operator CRDs (`GrafanaFolder`, `GrafanaDashboard`, `GrafanaDatasource`) to correctly report sync status.
- **Probers**: Continuously checked by Blackbox probers internally within `cl01tl` and externally from remote nodes (`ps08rp`, `ps09rp`).

## Deployed Resources

| Component              | Details                                                 |
| ---------------------- | ------------------------------------------------------- |
| **Compute (Requests)** | `204m` CPU / `1.6Gi` Memory                             |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (local-storage)                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`argocd.alexlebens.dev`) |
| **Database / Cache**   | Valkey Cache                                            |
| **Authentication**     | Pocket ID (OIDC SSO)                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.6.7`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/argocd)
- **App Sources:**
    - [github.com/argoproj/argo-cd](https://github.com/argoproj/argo-cd)
    - [github.com/argoproj-labs/mcp-for-argocd](https://github.com/argoproj-labs/mcp-for-argocd)
    - [github.com/argoproj-labs/mcp-for-argocd/pkgs/container/mcp-for-argocd](https://github.com/argoproj-labs/mcp-for-argocd/pkgs/container/mcp-for-argocd)
    - [github.com/argoproj/argo-helm/tree/main/charts/argo-cd](https://github.com/argoproj/argo-helm/tree/main/charts/argo-cd)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
