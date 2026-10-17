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

Local Path Provisioner provides a way for Kubernetes workloads to dynamically provision persistent local storage utilizing node NVMe drives. It is utilized when workloads require raw disk performance and direct local storage access without network filesystem latency or distributed block-storage overhead.

Primarily used by distributed systems with native application-level clustering and data replication—such as [Garage S3 Storage](./garage-operator.md) and clustered database backends—where IOPS and low-latency storage directly improve throughput and cluster synchronization.

### Key Features

- **Dynamic Provisioning:** Automatically provisions host directories on `/var/mnt/local-storage` upon persistent volume claim (PVC) creation.
- **Node Affinity & Pinning:** Binds storage volumes to specific cluster nodes labeled with `node-role.kubernetes.io/local-storage-node` using `WaitForFirstConsumer` binding mode.
- **Automated Lifecycle Management:** Automatically initializes directory permissions via helper pods upon provisioning and reclaims or purges volumes upon deletion.
- **Health Probing:** Built-in HTTP health endpoints on `:8080` (`/health` and `/ready`) ensuring reliable provisioner availability.

## Deployed Resources

| Component              | Details                                           |
| ---------------------- | ------------------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `30Mi` Memory                         |
| **Storage Class**      | `local-path` (`hostPath`, `WaitForFirstConsumer`) |
| **Host Storage Path**  | `/var/mnt/local-storage` on designated nodes      |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.0.37`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/local-path-provisioner)
- **App Sources:**
    - [github.com/rancher/local-path-provisioner](https://github.com/rancher/local-path-provisioner)
    - [hub.docker.com/r/rancher/local-path-provisioner](https://hub.docker.com/r/rancher/local-path-provisioner)
    - [hub.docker.com/_/busybox](https://hub.docker.com/_/busybox)
    - [github.com/containeroo/helm-charts/tree/master/charts/local-path-provisioner](https://github.com/containeroo/helm-charts/tree/master/charts/local-path-provisioner)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
