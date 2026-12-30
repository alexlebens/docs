---
title: Talos
description: >-
    Jobs to automate the maintainance of the underlying OS, Talos Linux.
icon: simple/talos
---

<h1 align="center">Talos</h1>

<figure markdown="span">
  ![Talos](/images/logos/talos.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automated tooling for managing the host OS.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyft6m6qvi8c?orgId=1" class="md-button md-button--grafana">Etcd Grafana Dashboard</a>
</div>

</br>

## Notes

Automated tooling and scheduled tasks for maintaining the underlying immutable Talos Linux host OS across control plane and worker nodes.

> [!NOTE]
> **Wildcard DNS + `ndots:5`:** Node `/etc/resolv.conf` search domains containing `alexlebens.dev` cause Kubernetes pods to resolve cross-cluster names like `cl02tl-api.alexlebens.dev` as `cl02tl-api.alexlebens.dev.alexlebens.dev` (matching the `*.alexlebens.dev` wildcard). Keep `searchDomains.disableDefault: true` set on Talos nodes.

### Key Features

- **Automated etcd Backups:** Generates regular snapshots of the etcd database and syncs them across multi-tier S3 storage buckets for disaster recovery.
- **Automated Defragmentation:** Executes periodic maintenance jobs to defragment etcd database storage across control plane nodes.
- **Read-Only Agent RBAC:** Provisions the `agent-readonly` `ServiceAccount` and `ClusterRole` for sandboxed diagnostics (`get`/`list`/`watch` across workloads and CRDs without access to `secrets` or `pods/exec`).
- **CI Dry-Run RBAC:** Provisions the `ci-dryrun` `ServiceAccount`, non-expiring `ci-dryrun-token` `Secret`, and `cluster-admin` binding restricted by `ValidatingAdmissionPolicy/ci-dryrun-only` so GitLab CI can run server-side `kubectl` dry-runs without permitting persistent mutations.
- **Observability:** Tracks etcd cluster health, storage usage, and leader elections with automated alerts and Grafana dashboards.

## Schedules & Backups

| Job Type          | Schedule     |
| ----------------- | ------------ |
| S3 Bucket Backups | `0 3 * * *`  |
| S3 Bucket Backups | `0 4 * * *`  |
| Talos Tasks       | `0 2 * * *`  |
| Talos Tasks       | `10 0 * * 0` |
| Talos Tasks       | `20 0 * * 0` |
| Talos Tasks       | `30 0 * * 0` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [Talos Upgrade 1.12.0](../../Guides/Talos/talos-upgrade-1-12-0.md)
- [Talos Upgrade Generic](../../Guides/Talos/talos-upgrade-generic.md)

## Sources

- **Version:** `v0.1.0-beta.3-10-gb9fd478`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl01tl/helm/talos)
- **App Sources:**
    - [github.com/siderolabs/talos](https://github.com/siderolabs/talos)
    - [github.com/siderolabs/talos-backup](https://github.com/siderolabs/talos-backup)
    - [github.com/Angatar/s3cmd](https://github.com/Angatar/s3cmd)
    - [github.com/siderolabs/talos/pkgs/container/talosctl](https://github.com/siderolabs/talos/pkgs/container/talosctl)
    - [github.com/siderolabs/talos-backup/pkgs/container/talos-backup](https://github.com/siderolabs/talos-backup/pkgs/container/talos-backup)
    - [hub.docker.com/r/d3fk/s3cmd](https://hub.docker.com/r/d3fk/s3cmd)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
