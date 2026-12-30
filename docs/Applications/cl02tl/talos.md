---
title: Talos
description: >-
    Jobs to automate the maintenance and etcd backups of the underlying OS, Talos Linux, on cl02tl.
icon: simple/talos
---

<h1 align="center">Talos</h1>

<figure markdown="span">
  ![Talos](/images/logos/talos.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automated tooling for managing the host OS and etcd lifecycle on <code>cl02tl</code>.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/dfoyft6m6qvi8c?orgId=1" class="md-button md-button--grafana">Etcd Grafana Dashboard</a>
</div>

</br>

## Notes

Automated tooling and scheduled tasks for maintaining the underlying immutable Talos Linux host OS across `cl02tl` control plane nodes (`talos-cm7-qxj`, `talos-vn5-68c`, `talos-lwc-dyj`).

### Key Features

- **Automated etcd Backups:** Runs daily `talos-backup` CronJobs (`S3_PREFIX: cl02tl/etcd`, `CLUSTER_NAME: cl02tl`) staggered from `cl01tl` (`02:30`, `03:30`, `04:30` `America/Chicago`), encrypting snapshots with age (`AGE_X25519_PUBLIC_KEY`) and storing them in the existing `talos-backups` buckets on Tiers A (`ps02sn`), C (`ps10rp`), and D (`cs01bb`). Each job pairs with an `s3-prune` container (`28d` retention on A/C, `14d` on D) that notifies [Ntfy](../cl01tl/ntfy.md) over `https://ntfy.alexlebens.dev`.
- **Automated Defragmentation:** Executes staggered weekly `talosctl etcd defrag` CronJobs on Sundays (`01:10`, `01:20`, `01:30` `America/Chicago`) across `talos-cm7-qxj`, `talos-vn5-68c`, and `talos-lwc-dyj` using `talosconfig` synced from [OpenBao](../cl01tl/openbao.md) (`/cl02tl/talos/talosconfig`) via External Secrets Operator.
- **OpenBao Secrets:** Reuses the existing `talos-backups` S3 credentials and config directly from `/s3/{a,c,d}/keys/talos-backups` and `/s3/{a,c,d}/config`, while reading the age public key from `/cl02tl/talos/etcd-backup` and `talosconfig` from `/cl02tl/talos/talosconfig`.
- **Read-Only Agent RBAC:** Provisions the `agent-readonly` `ServiceAccount` and `ClusterRole` for sandboxed diagnostics (`get`/`list`/`watch` across workloads and CRDs without access to `secrets` or `pods/exec`).
- **CI Dry-Run RBAC:** Provisions the `ci-dryrun` `ServiceAccount`, non-expiring `ci-dryrun-token` `Secret`, and `cluster-admin` binding restricted by `ValidatingAdmissionPolicy/ci-dryrun-only` so GitLab CI can run server-side `kubectl` dry-runs without permitting persistent mutations.

## Schedules & Backups

| Job Type          | Schedule     |
| ----------------- | ------------ |
| S3 Bucket Backups | `30 3 * * *` |
| S3 Bucket Backups | `30 4 * * *` |
| Talos Tasks       | `10 1 * * 0` |
| Talos Tasks       | `20 1 * * 0` |
| Talos Tasks       | `30 1 * * 0` |
| Talos Tasks       | `30 2 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [Talos Upgrade 1.12.0](../../Guides/Talos/talos-upgrade-1-12-0.md)
- [Talos Upgrade Generic](../../Guides/Talos/talos-upgrade-generic.md)

## Sources

- **Version:** `v0.1.0-beta.3-10-gb9fd478`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl02tl/helm/talos)
- **App Sources:**
    - [github.com/siderolabs/talos](https://github.com/siderolabs/talos)
    - [github.com/siderolabs/talos-backup](https://github.com/siderolabs/talos-backup)
    - [github.com/Angatar/s3cmd](https://github.com/Angatar/s3cmd)
    - [github.com/siderolabs/talos/pkgs/container/talosctl](https://github.com/siderolabs/talos/pkgs/container/talosctl)
    - [github.com/siderolabs/talos-backup/pkgs/container/talos-backup](https://github.com/siderolabs/talos-backup/pkgs/container/talos-backup)
    - [hub.docker.com/r/d3fk/s3cmd](https://hub.docker.com/r/d3fk/s3cmd)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
