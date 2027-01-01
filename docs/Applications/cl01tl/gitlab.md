---
title: GitLab
description: >-
    GitLab Community Edition is a complete DevOps platform providing Git hosting, issue tracking, and CI/CD.
icon: simple/gitlab
---

<h1 align="center">GitLab</h1>

<figure markdown="span">
  ![GitLab](/images/logos/gitlab.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![GitLab](/images/logos/gitlab-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A complete DevOps platform providing Git hosting, issue tracking, and CI/CD.</figcaption>
</figure>

<div align="center">
  <a href="https://gitlab.alexlebens.dev/explore/projects" class="md-button md-button--app">Gitlab</a>
</div>

</br>

## Notes

GitLab CE is the homelab forge (`https://gitlab.alexlebens.dev`, group `homelab`, e.g. `homelab/infrastructure`),
replacing [Gitea](./gitea.md). See the
[GitLab & Kargo Migration Plan](../../Infrastructure/Plans/gitlab-kargo-migration.md). CI/CD for `infrastructure`,
`helm-charts`, `docs`, and `blog` runs on GitLab CI (`.gitlab-ci.yml`), and OpenTofu state is stored in the GitLab
Terraform state backend. Gitea remains deployed only for temporary rollback.

### Key Features

- **Official Helm Chart, Slimmed Down:** Uses the `gitlab/gitlab` chart (CE edition) with the bundled PostgreSQL, Redis,
  MinIO, Registry, NGINX, cert-manager, Envoy Gateway, and Prometheus disabled. Container images are served by
  [Harbor](./harbor.md) and routing by the existing Traefik Gateway.
- **GitLab Runner (Kubernetes Executor):** Runs a 2-replica HA `gitlab-runner` in the `gitlab` namespace with
  PodDisruptionBudget, topology spread across nodes, least-privilege RBAC, and `ServiceMonitor` metrics. Connects
  internally to `http://gitlab-webservice-default.gitlab:8181` (bypassing Cloudflare/Anubis), uses
  `harbor.alexlebens.dev/ci-images/runner:latest` (built weekly from `homelab/ci-images` on Ubuntu 26.04 with
  pre-bundled `mise` tools, `helm-unittest`, `bats` helpers, and Trivy DB) as the default job image, stores distributed
  CI cache in Garage S3
  (`gitlab-assets/runner-cache`, excluded from S3 backups), and syncs its `glrt-` authentication token from OpenBao
  (`/cl01tl/gitlab/runner`).
- **Kubernetes Agent Server (KAS):** Runs a 2-replica HA `gitlab-kas` with `ServiceMonitor` metrics, exposed internally
  via Traefik Gateway `HTTPRoute` (`gitlab-kas`) at `kas.alexlebens.dev` (`/` for `wss://` agent connections on port
  `8150` and `/k8s-proxy` for the Kubernetes API proxy on port `8154`).
- **Shared BuildKit Daemon (`buildkitd`):** Runs a single `moby/buildkit` deployment inside the `gitlab` namespace
  (`tcp://buildkitd.gitlab:1234`) with a `12Gi` ephemeral cache (10 GB GC) and the Harbor Docker Hub proxy mirror
  (`harbor.alexlebens.dev/proxy-hub.docker`), shared by all GitLab CI image builds (`blog`, `docs`, etc.) so CI runner
  job pods remain unprivileged on Talos Linux.
- **Harbor Integration:** GitLab's bundled Container Registry remains disabled. [Harbor](./harbor.md)
  (`harbor.alexlebens.dev`) is integrated via GitLab's native instance-level Harbor integration using a Harbor system
  robot account, exposing **Operate → Harbor Registry** and injecting `$HARBOR_*` variables into CI pipelines.
- **Memory-Lean High Availability:** `webservice`, `sidekiq`, and `gitlab-shell` run 2 replicas each with hard
  `podAntiAffinity` and PodDisruptionBudgets. A single Gitaly (no Praefect) stores repositories on a `ceph-block`
  volume, using the `ha-pre-evict` label and 30s `tolerationSeconds` for fast reschedule.
- **Dedicated Database & Cache:** CloudNativePG PostgreSQL cluster (3 instances, `switchoverDelay: 30`, explicitly
  image-pinned to PostgreSQL 19 `ghcr.io/cloudnative-pg/postgresql:19.0-standard-trixie` instead of tracking
  `ClusterImageCatalog` so major upgrades stay manually coordinated with `gitlab-toolbox-ce`'s bundled `pg_dump`) and an
  HA Valkey cluster (`3` Valkey + `3` Sentinels + `2` HAProxy) connected via `gitlab-valkey-haproxy.gitlab:6379`. A
  dedicated standalone `gitlab-valkey-renovate` instance (`gitlab-valkey-renovate.gitlab:6379`, `maxmemory 1gb`,
  `volatile-lru`) provides isolated caching for Renovate CI pipelines.
- **Object Storage:** Artifacts, LFS, uploads, packages, external diffs, Terraform state, CI secure files, dependency
  proxy, backups, and temp uploads use distinct prefixes inside the `gitlab-assets` bucket on [`garage-b`](./garage-b.md),
  with scheduled Tier A, Tier C, and Tier D backups excluding `tmp/**`.
- **Connectivity & Exposure:** Internal access via Traefik Gateway `HTTPRoute` (`gitlab.alexlebens.dev`), private
  remote access via Tailscale Ingress (`gitlab-cl01tl`), public web access via `cloudflared` + Anubis PoW proxy
  (backed by Valkey DB 1), and Git over SSH via `gitlab-sshd` (supporting post-quantum `ssh-mldsa44-ed25519` keys) on a
  Cilium LoadBalancer + Tailscale (`tailscale.com/expose: "true"`) at `ssh.gitlab.alexlebens.dev:2222` (`10.234.0.37:2222`).
- **Backups:** `toolbox.backups.cron` runs `backup-utility` daily at `0 0 * * *` (using a `10Gi` `local-storage`
  generic ephemeral volume) with `--skip` for `db` (while `gitlab-toolbox-ce` ships `pg_dump` 18 against PostgreSQL 19;
  CloudNativePG handles PostgreSQL backups) and S3 object prefixes, bundling Gitaly into `gitlab-assets/backups`, and
  prunes old tarballs to retain the latest 14 backups (scoped to `backups/*_gitlab_backup.tar` so live object-storage
  prefixes are untouched). The `s3-bucket.backups` jobs mirror both the live object prefixes and `backups/` to Tier A
  (`ps02sn`, `15 0 * * *`), Tier C (`ps10rp`, `15 0 * * 0`), and Tier D (Backblaze B2, `20 0 * * 0`), excluding `tmp/**`.
- **Outbound Email:** Configured to relay through the internal Postfix service (`postfix.postfix.svc.cluster.local:25`).
- **Authentication:** Single sign-on through Pocket ID (OIDC, `openid_connect` omniauth provider).
- **Secrets:** The root password (`/cl01tl/gitlab/config`), `gitlab-rails-secret` (`secrets.yml` at
  `/cl01tl/gitlab/rails`), and Anubis signing key (`/cl01tl/gitlab/anubis`, `ED25519_PRIVATE_KEY_HEX`) are synced from
  OpenBao. The Rails secret must be preserved to restore any backup.

### Open Items

- Deploy `gitlab-agent` (`agentk`) once a GitLab project repository with `.gitlab/agents/cl01tl/config.yaml` is imported.
- Re-enable `db` in `toolbox.backups.cron` once `gitlab-toolbox-ce` ships `pg_dump` 19.

## Deployed Resources

## Schedules & Backups

| Job Type          | Schedule      |
| ----------------- | ------------- |
| Gitlab Tasks      | `0 0 * * *`   |
| Postgres Backups  | `0 0 6 * * *` |
| S3 Bucket Backups | `15 0 * * *`  |
| S3 Bucket Backups | `15 0 * * 0`  |
| S3 Bucket Backups | `20 0 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v19.7.0`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/gitlab)
- **App Sources:**
    - [gitlab.com/gitlab-org/charts/gitlab](https://gitlab.com/gitlab-org/charts/gitlab)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
