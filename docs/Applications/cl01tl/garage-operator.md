---
title: Garage Operator
description: >-
    Automates the deployment and management of Garage, an open-source distributed S3-compatible object storage service, on Kubernetes.
icon: material/server-network
---

<h1 align="center">Garage Operator</h1>

<figure markdown="span">
  ![Garage Operator](/images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automates the deployment and management of Garage, an open-source distributed S3-compatible object storage service, on Kubernetes.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

Automates the lifecycle, cluster layout orchestration, node joining, and credential management of Garage S3 object storage clusters on Kubernetes.

Manages Custom Resource Definitions (CRDs) including:

- `GarageCluster`: Defines cluster topology, replication factor, storage volumes, and domain endpoints.
- `GarageNode`: Represents individual physical or virtual storage daemons in the cluster.
- `GarageBucket`: Declares S3 buckets, quotas, and website hosting configurations.
- `GarageKey`: Provisions S3 API credentials with granular bucket permissions.

### Controller Architecture & Decoupled Observability

The operator runs in the `garage-operator` namespace with decoupled telemetry and alert rules:

- **Operator Metrics & Alerts**: Dispatches controller health metrics via `ServiceMonitor` and includes Prometheus alerting rules for controller operations and cluster reconciliation failures.
- **Cluster Isolation**: Storage clusters are provisioned as independent standalone charts (`garage-b` in namespace `garage-b`), allowing independent upgrades, lifecycle management, and resource allocation.
- **Migration Role**: During the transition to standalone namespace charts, `garage-operator` maintains the active legacy `garage-cluster-b` and UI until workloads finish migrating to the new `garage-b` instance.

### Storage Tiers & Related Deployments

- **[Garage Cluster A](./garage-a.md)**: Primary on-premise bulk S3 object storage (**Tier A (`a_ps02sn`)**) running directly on Synology DSM (`ps02sn`).
- **[Garage Cluster B](./garage-b.md)**: In-cluster high-performance 3-node NVMe S3 object storage (**Tier B (`b_cl01tl`)**) running across Talos worker nodes.
- **[Garage on ps10rp](../ps10rp/garage.md)**: Standalone edge on-premise S3 storage (**Tier C (`c_ps10rp`)**) on Raspberry Pi.
- **Backblaze B2**: Disaster recovery cloud object storage (**Tier D (`d_cs01bb`)**).

## Deployed Resources

| Component              | Details                                                                                              |
| ---------------------- | ---------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `110m` CPU / `256Mi` Memory                                                                          |
| **Connectivity**       | HTTPRoute via traefik-gateway (`*.b.s3.alexlebens.dev, b-ui.s3.alexlebens.dev, b.s3.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO `AlexAuth`, platform-admin group)                                                |
| **Observability**      | Blackbox Probe, Prometheus Operator ServiceMonitor, PrometheusRule, Grafana Dashboard                |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.8.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/garage-operator)
- **App Sources:**
    - [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
    - [github.com/rajsinghtech/garage-operator](https://github.com/rajsinghtech/garage-operator)
    - [github.com/Noooste/garage-ui](https://github.com/Noooste/garage-ui)
    - [hub.docker.com/r/dxflrs/garage](https://hub.docker.com/r/dxflrs/garage)
    - [github.com/rajsinghtech/garage-operator/pkgs/container/garage-operator](https://github.com/rajsinghtech/garage-operator/pkgs/container/garage-operator)
    - [hub.docker.com/r/noooste/garage-ui](https://hub.docker.com/r/noooste/garage-ui)
    - [github.com/rajsinghtech/charts/tree/main/charts/garage-operator](https://github.com/rajsinghtech/charts/tree/main/charts/garage-operator)
    - [github.com/Noooste/garage-ui/tree/main/helm/garage-ui](https://github.com/Noooste/garage-ui/tree/main/helm/garage-ui)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
