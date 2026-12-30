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

- **Multi-Provider CI/CD Aggregation:** Monitors and manages workflows across [GitHub Actions](https://github.com/alexlebens/helm-charts), [GitLab CI/CD](gitlab.md) pipelines (`homelab/infrastructure`, `homelab/helm-charts`, `homelab/docs`, and `homelab/blog`, authenticated with the `pipedash-bot` token from OpenBao `/cl01tl/gitlab/users/pipedash-bot`), [Argo CD](argocd.md) GitOps applications, and [Komodo](komodo.md) stacks from a single dashboard.
- **Declarative Provider Configuration:** Providers, polling intervals, and repository/application filters are declaratively provisioned via `config.toml` and automatically synchronized with the database on startup.
- **Encrypted Credential Storage & Vault Lock:** Provider API tokens are injected from [OpenBao](openbao.md) via `ExternalSecret` and stored encrypted at rest using the Pipedash vault key (`PIPEDASH_VAULT_PASSWORD`), which also protects the web UI and REST API via Bearer token authentication.
- **Database & Storage:** Backed by a dedicated CloudNativePG PostgreSQL 18 cluster with automated S3 object store backups, paired with a 2Gi Ceph-block PVC (`pipedash-data`) backed up across Tier A, Tier C, and Tier D via VolSync.
- **Security & Hardening:** Runs as non-root (UID/GID `1000`) with a read-only root filesystem (`readOnlyRootFilesystem: true`), drops `ALL` Linux capabilities, and enforces `RuntimeDefault` seccomp profiles.

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `84m` CPU / `190Mi` Memory                                    |
| **Storage Requested**  | 14Gi Total &mdash; `2Gi` (ceph-block), `12Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`pipedash.alexlebens.dev`)     |
| **Database / Cache**   | CloudNativePG (PostgreSQL)                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor                                |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 50 6 * * *` |
| VolSync Backups  | `30 10 * * *`  |
| VolSync Backups  | `55 10 * * 1`  |
| VolSync Backups  | `55 9 * * 1`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.16.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/pipedash)
- **App Sources:**
    - [github.com/hcavarsan/pipedash](https://github.com/hcavarsan/pipedash)
    - [github.com/hcavarsan/pipedash/pkgs/container/pipedash-web](https://github.com/hcavarsan/pipedash/pkgs/container/pipedash-web)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
