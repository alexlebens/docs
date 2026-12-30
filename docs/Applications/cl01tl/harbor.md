---
title: Harbor
description: >-
    Harbor is an open source trusted cloud native registry project that stores, signs, and scans content.
icon: simple/harbor
---

<h1 align="center">Harbor</h1>

<figure markdown="span">
  ![Harbor](/images/logos/harbor.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source trusted cloud native registry project that stores, signs, and scans content.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoydl7ssm22of?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://harbor.alexlebens.dev" class="md-button md-button--app">Harbor</a>
</div>

</br>

## Notes

Harbor serves as the primary artifact registry and pull-through caching proxy for the homelab.

[Talos](./talos.md) is configured to direct container pulls to Docker Hub, GitHub Container Registry, and upstream registries through Harbor first, caching layers locally to avoid upstream rate limits. Any custom images built via GitLab CI/CD pipelines are also pushed and stored here for cluster deployment.

Storage is backed by [Garage](./garage-b.md), which is NVMe backed.

### Key Features

- **OCI Artifact & Helm Chart Registry:** Hosts private container images and Helm charts with tag immutability, artifact signing, and role-based access control.
- **Pull-Through Caching Proxy:** Accelerates cluster pod startup and prevents upstream rate limiting by caching Docker Hub and GHCR image layers.
- **S3 Object Storage Backend:** Registry blobs and chart packages are backed by in-cluster Tier B Garage S3 (`harbor-registry` on [`garage-b`](garage-b.md)).
- **Vulnerability Scanning:** Built-in Trivy security scanner continuously analyzes container images for known CVEs with a persistent 10Gi Ceph block cache.
- **Dedicated Database & Caching:** Supported by a dedicated CloudNativePG Postgres 18 cluster (`switchoverDelay: 30`) with scheduled daily backups and an HA Valkey cluster (`3` Valkey replicas + `3` Sentinels + `2` HAProxy pods) connected via `harbor-valkey-haproxy.harbor:6379`.
- **High Availability Topology:** Core components (`portal`, `core`, `jobservice`, `registry`, `exporter`) run 2 replicas each with `RollingUpdate`, `topologySpreadConstraints` (`maxSkew: 1`, `DoNotSchedule`), and `minAvailable: 1` `PodDisruptionBudget`s.
- **Authentication & RBAC:** Single sign-on integrated with Pocket ID (OIDC) restricted to platform administrators.
- **Observability:** Metrics scraped across portal, core, jobservice, and registry via Prometheus ServiceMonitor (`harbor-exporter`), complemented by synthetic Blackbox probes and a dedicated Grafana dashboard.

### Project Management (OpenTofu)

Harbor projects (visibility, storage quota, vulnerability scanning, SBOM generation, and proxy-cache registry binding) are declared in `tofu/harbor/locals.tf` in the infrastructure repository and managed with the `goharbor/harbor` provider. State is stored in the GitLab Terraform state backend (`homelab/infrastructure` project) under `harbor`.

- Registry endpoints/credentials are not managed by OpenTofu; registries are referenced by name. Retention policies are managed only for projects with a `retention` block (currently `ci-images`, `images`, `models`: keep the N most recently pushed artifacts); the proxy-cache projects' retention rules remain configured in Harbor.
- Authentication uses a dedicated Harbor system robot account whose credentials (`username`, `password`) live in OpenBao at `/cl01tl/harbor/tofu`. The `tofu-harbor-plan` (PR) and `tofu-harbor-apply` (merge to `main`) workflows authenticate to OpenBao via `mise run tofu:fetch-secrets` (`TF_VAR_openbao_token`), and OpenTofu reads `/cl01tl/harbor/tofu` directly using an ephemeral `vault_kv_secret_v2` resource.
- Projects created in the Harbor UI can be adopted by adding them to `locals.tf` and importing them with a temporary `import` block or `tofu import 'harbor_project.this["<name>"]' /projects/<id>` (retention policies: `/retentions/<id>`).

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `256m` CPU / `1.2Gi` Memory                                    |
| **Storage Requested**  | 23Gi Total &mdash; `10Gi` (ceph-block), `13Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`harbor.alexlebens.dev`)        |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                       |
| **Authentication**     | Pocket ID (OIDC SSO)                                           |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard              |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 30 5 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.16.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/harbor)
- **App Sources:**
    - [github.com/goharbor](https://github.com/goharbor)
    - [github.com/orgs/goharbor/packages](https://github.com/orgs/goharbor/packages)
    - [github.com/goharbor/harbor-helm](https://github.com/goharbor/harbor-helm)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
