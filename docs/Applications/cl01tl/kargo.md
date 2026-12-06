---
title: Kargo
description: >-
    Kargo is an application lifecycle orchestration and GitOps promotion platform for Kubernetes.
icon: material/ferry
---

<h1 align="center">Kargo</h1>

<figure markdown="span">
  ![Kargo](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Application lifecycle orchestration and GitOps promotion platform for Kubernetes.</figcaption>
</figure>

</br>

## Notes

Declarative GitOps promotion engine on `cl01tl` that automates Helm manifest rendering, Git branch/PR promotion, and [Argo CD](./argocd.md) synchronization.

### GitOps Promotion Architecture

- **Role in Cluster**: Replaces custom CI manifest-rendering workflows (`render-manifests.yaml` and `argocd-sync.yaml`) with native `Warehouse`, `Stage`, and `Promotion` CRDs (see [GitLab & Kargo Migration Plan](../../Infrastructure/Plans/gitlab-kargo-migration.md)).
- **`cl01tl` Project & Stages**: Manages the `cl01tl` Kargo `Project`, `ProjectConfig`, reusable `render-helm-chart` `PromotionTask`, and per-app `Warehouse` + `Stage` resources (incrementally onboarded from `gitops.apps` in `kargo/values.yaml`).
- **Direct-Push Promotion Pipeline**: On changes to `clusters/cl01tl/helm/<app>` on `main`, `Warehouse` creates Freight (`discoveryLimit: 3`, `interval: 24h` fallback) and `ProjectConfig` triggers the `Stage` (`autoPromotionEnabled: true` by default; `autoPromote: false` for manual promotion of core charts in the Kargo UI), running `git-clone` → `git-clear` → `helm-template` → `git-commit` → `git-push` (to `manifests`) → `argocd-update`.
- **Webhook-Driven Discovery**: A Gitea webhook receiver (`gitea`) in `ProjectConfig` (backed by an ESO-generated `Password` secret `kargo-gitea-webhook-secret`) triggers targeted `Warehouse` refreshes only for charts whose `includePaths` changed.
- **Shared Gitea Credentials**: An `ExternalSecret` (`kargo-gitea-credentials`) in `kargo-shared-resources` syncs `/cl01tl/gitea/users/bot` (`token`) from OpenBao with `kargo.akuity.io/cred-type: git`.
- **Argo CD Authorization**: `application-set-cl01tl` stamps `kargo.akuity.io/authorized-stage: 'cl01tl:<app>'` on generated Argo CD Applications so `argocd-update` can trigger and track syncs.
- **Components**: Runs `kargo-api`, `kargo-controller`, `kargo-management-controller`, `kargo-webhooks-server`, `kargo-external-webhooks-server`, and the hourly `kargo-garbage-collector` CronJob in the `kargo` namespace.
- **Security Hardening**: All workloads run non-root with `readOnlyRootFilesystem: true`, dropped `ALL` capabilities, and `RuntimeDefault` seccomp profiles; `kargo-controller` mounts an `emptyDir` volume at `/tmp` for transient Git and Helm workspaces.

### Authentication & Access

- **Pocket ID PKCE SSO**: Protected via native OIDC integration with [Pocket ID](./pocket-id-operator.md) (`auth.alexlebens.dev`) using a public PKCE `PocketIDOIDCClient` (no client secret).
- **RBAC**: Users in the `platform-admin` group are automatically granted Kargo admin privileges (`admins.claims.groups: ["platform-admin"]`); the built-in static admin account is disabled.
- **CLI Support**: Registered callback URLs include both `https://kargo.alexlebens.dev/login` (Web UI) and `http://localhost/auth/callback` (`kargo` CLI).

### Argo CD & Webhook Integration

- **Argo CD Integration**: Configured with `controller.argocd.integrationEnabled: true` targeting the `argocd` namespace and deep-linked to `https://argocd.alexlebens.dev`. Argo Rollouts integration is disabled.
- **External Webhooks**: Exposed via the Traefik `HTTPRoute` at `https://kargo.alexlebens.dev/webhooks` (rewritten to `/` before forwarding to `kargo-external-webhooks-server:80`).
- **Internal Webhook TLS**: `kargo-webhooks-server` uses a self-signed certificate managed by [cert-manager](./cert-manager.md).

### Observability

- **Metrics**: Prometheus `ServiceMonitor` resources are enabled for `kargo-controller`, `kargo-management-controller`, and `kargo-webhooks-server`.
- **Prometheus Alerts**: `PrometheusRule/kargo` fires Alertmanager → [ntfy](./ntfy.md) alerts for `KargoPromotionStepFailed`, `KargoStageNotReady`, and `KargoControllerDown`.
- **Probers**: Health endpoints (`/healthz`) are monitored internally (`http://kargo-api.kargo:80/healthz`) and externally (`https://kargo.alexlebens.dev/healthz`) via Blackbox probes.

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.12.8`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kargo)
- **App Sources:**
    - [github.com/akuity/kargo](https://github.com/akuity/kargo)
    - [github.com/akuity/kargo/tree/main/charts/kargo](https://github.com/akuity/kargo/tree/main/charts/kargo)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
