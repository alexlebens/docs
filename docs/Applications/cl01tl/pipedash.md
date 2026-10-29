---
title: Pipedash
description: >-
    Unified CI/CD pipeline dashboard for monitoring and managing workflows across multiple providers.
icon: material/pipe
---

<h1 align="center">Pipedash</h1>

<figure markdown="span">
  ![Pipedash](/images/logos/pipedash.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Unified CI/CD pipeline dashboard for monitoring and managing workflows across multiple providers.</figcaption>
</figure>

<div align="center">
  <a href="https://pipedash.alexlebens.dev" class="md-button md-button--app">Pipedash</a>
</div>

</br>

## Notes

Pipedash is a self-hosted unified CI/CD pipeline dashboard built in Rust that aggregates workflow runs, deployment statuses, and execution logs across multiple providers into a single interface.

### Key Features

- **Multi-Provider CI/CD Aggregation:** Monitors and manages workflows across [GitHub Actions](https://github.com/alexlebens/helm-charts), [Gitea Actions](gitea.md) (`infrastructure`, `docs`, and `helm-charts`), and [Argo CD](argocd.md) GitOps applications from a single dashboard.
- **Declarative Provider Configuration:** Providers, polling intervals, and repository/application filters are declaratively provisioned via `config.toml` and automatically synchronized with the database on startup.
- **Encrypted Credential Storage:** Provider API tokens are injected from [OpenBao](openbao.md) via `ExternalSecret` and stored encrypted at rest using the Pipedash vault key (`PIPEDASH_VAULT_PASSWORD`).
- **Authentication:** Protected behind [Pocket ID](pocket-id-operator.md) (OIDC SSO) via an `oauth2-proxy` sidecar, restricting access to the `platform-admin` group.
- **Database & Storage:** Backed by a dedicated CloudNativePG PostgreSQL 18 cluster with automated S3 object store backups, paired with a 2Gi Ceph-block PVC (`pipedash-data`) backed up across Tier A, Tier C, and Tier D via VolSync.
- **Security & Hardening:** Runs as non-root (UID/GID `1000`) with a read-only root filesystem (`readOnlyRootFilesystem: true`), drops `ALL` Linux capabilities, and enforces `RuntimeDefault` seccomp profiles.

## Deployed Resources

| Component              | Details                                                   |
| ---------------------- | --------------------------------------------------------- |
| **Compute (Requests)** | `6m` CPU / `40Mi` Memory                                  |
| **Storage Requested**  | 2Gi Total &mdash; `2Gi` (ceph-block)                      |
| **Connectivity**       | HTTPRoute via traefik-gateway (`pipedash.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                |
| **Authentication**     | Pocket ID (OIDC SSO)                                      |
| **Observability**      | Blackbox Probe, ServiceMonitor                            |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 45 7 * * *` |
| VolSync Backups  | `10 10 * * 5`  |
| VolSync Backups  | `10 11 * * 5`  |
| VolSync Backups  | `35 12 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.6.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pipedash)
- **App Sources:**
    - [pipedash.app](https://pipedash.app)
    - [github.com/hcavarsan/pipedash](https://github.com/hcavarsan/pipedash)
    - [github.com/hcavarsan/pipedash/pkgs/container/pipedash-web](https://github.com/hcavarsan/pipedash/pkgs/container/pipedash-web)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)