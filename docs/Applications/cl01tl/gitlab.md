---
title: GitLab
description: >-
    GitLab Community Edition is a complete DevOps platform providing Git hosting, issue tracking, and CI/CD.
icon: simple/gitlab
---

<h1 align="center">GitLab</h1>

<div align="center">
</div>

</br>

## Notes

GitLab CE is the planned replacement for [Gitea](./gitea.md), see the
[GitLab & Kargo Migration Plan](../../Infrastructure/Plans/gitlab-kargo-migration.md). It is deployed side-by-side with
Gitea (Phase 2) until repositories, CI pipelines, and OpenTofu state are migrated.

### Key Features

- **Official Helm Chart, Slimmed Down:** Uses the `gitlab/gitlab` chart (CE edition) with the bundled PostgreSQL, Redis,
  MinIO, Registry, NGINX, cert-manager, Envoy Gateway, Prometheus, and Runner disabled. Container images are served by
  [Harbor](./harbor.md) and routing by the existing Traefik Gateway.
- **Memory-Lean High Availability:** `webservice`, `sidekiq`, and `gitlab-shell` run 2 replicas each with hard
  `podAntiAffinity` and PodDisruptionBudgets. A single Gitaly (no Praefect) stores repositories on a `ceph-block`
  volume, using the `ha-pre-evict` label and 30s `tolerationSeconds` for fast reschedule.
- **Dedicated Database & Cache:** CloudNativePG PostgreSQL cluster (3 instances, `switchoverDelay: 30`) and an HA Valkey
  cluster (`3` Valkey + `3` Sentinels + `2` HAProxy) connected via `gitlab-valkey-haproxy.gitlab:6379`.
- **Object Storage:** Artifacts, LFS, uploads, packages, and Terraform state are stored in the `gitlab-assets` bucket on
  [`garage-b`](./garage-b.md).
- **Authentication:** Single sign-on through Pocket ID (OIDC, `openid_connect` omniauth provider).
- **Secrets:** The root password and the `gitlab-rails-secret` (`secrets.yml`) are synced from OpenBao
  (`/cl01tl/gitlab/config` and `/cl01tl/gitlab/rails`). The Rails secret must be preserved to restore any backup.

### Open Items

- Git over SSH (`gitlab-shell`) is not yet exposed outside the cluster.
- `backup-utility` (Toolbox CronJob) is disabled until a dedicated backups bucket is available.
- GitLab Runner and the Gitea importer are covered in later migration phases.

## Deployed Resources

## Schedules & Backups

## Sources

- **Version:** `v19.7.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/gitlab)
- **App Sources:**
    - [gitlab.com/gitlab-org/charts/gitlab](https://gitlab.com/gitlab-org/charts/gitlab)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
