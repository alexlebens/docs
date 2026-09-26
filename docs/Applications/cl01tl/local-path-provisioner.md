---
title: Local Path Provisioner
description: >-
    Dynamically provisioning persistent local storage with Kubernetes
icon: simple/kubernetes
---

<h1 align="center">Local Path Provisioner</h1>

<figure markdown="span">
  ![Local Path Provisioner](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Dynamically provisioning persistent local storage with Kubernetes.</figcaption>
</figure>

</br>

## Notes

Storage for paths on the local node's NVME drive. When high performance, but non-redundant storage is required.

Primarily used by [Garage](./garage-operator.md) and the databases, [PostgreSQL](./cloudnative-pg.md) and [MariaDB](./mariadb-operator.md), since they have internal clustering and increasing their read/write speeds is very beneficial.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `20m` CPU / `30Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.0.37`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/local-path-provisioner)
- **App Sources:**
    - [github.com/rancher/local-path-provisioner](https://github.com/rancher/local-path-provisioner)
    - [hub.docker.com/r/rancher/local-path-provisioner](https://hub.docker.com/r/rancher/local-path-provisioner)
    - [github.com/containeroo/helm-charts/tree/master/charts/local-path-provisioner](https://github.com/containeroo/helm-charts/tree/master/charts/local-path-provisioner)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
