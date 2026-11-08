---
title: Garage Cluster B
description: >-
    In-cluster 3-node NVMe S3 object storage cluster running across Talos worker nodes in cl01tl.
icon: material/server-network
---

<h1 align="center">Garage Cluster B</h1>

<figure markdown="span">
  ![Garage](/images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>In-cluster 3-node NVMe S3 object storage cluster running across Talos worker nodes in cl01tl.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

Provides low-latency, high-performance in-cluster S3 object storage (**Tier B (`b_cl01tl`)**) running as a dedicated, distributed 3-node cluster across Talos worker nodes in `cl01tl`.

Backed by local NVMe solid-state storage via [Local Path Provisioner](./local-path-provisioner.md) with a replication factor of 3 and strict pod anti-affinity scheduling across cluster worker nodes. Managed declaratively by the [Garage Operator](./garage-operator.md).

Primarily used for latency-sensitive interactive web application data, user uploads, markdown assets, and immediate application objects provisioned through the [`s3-bucket`](../../Helm%20Charts/s3-bucket.md) chart (e.g. Reactive Resume, Memos, LibreChat, Web Assets).

### Architecture & Endpoints

- **Cluster S3 API Endpoint**: `http://cluster-b.garage-b:3900`
- **External Ingress S3 API**: `https://b.s3.alexlebens.dev` / `*.b.s3.alexlebens.dev`
- **Web Interface**: `https://b-ui.s3.alexlebens.dev` authenticated via [Pocket ID](./pocket-id-operator.md) OIDC Single Sign-On (`AlexAuth`).
- **Static Web Hosting**: Port `3902`, routed via Gateway API [ReferenceGrant](./web-assets.md) allowing cross-namespace HTTPRoutes (e.g., `web-assets`).
- **Telemetry Scraping**: Scraped by Prometheus via `ServiceMonitor` on the admin/metrics port (`3903`) with token authentication.

### Storage & Replication Configuration

| Setting                | Value                    | Description                                                 |
| ---------------------- | ------------------------ | ----------------------------------------------------------- |
| **Replication Factor** | `3`                      | Full 3-way data redundancy across nodes                     |
| **Metadata Volume**    | `10Gi` (`local-path`)    | Fast local NVMe metadata store per node                     |
| **Data Volume**        | `150Gi` (`local-path`)   | Local NVMe object block store per node                      |
| **Compression**        | `none`                   | Minimized CPU latency for high-throughput app I/O           |
| **Pod Anti-Affinity**  | `kubernetes.io/hostname` | Guarantees pods schedule onto distinct physical Talos nodes |

### OpenBao Secrets Integration

| Secret Name in K8s      | OpenBao Path                      | Key Attributes                               | Purpose                                                                               |
| ----------------------- | --------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------------- |
| `garage-operator-token` | `/cl01tl/garage/token`            | `admin-token`, `metrics-token`, `rpc-secret` | Authorizes cluster node RPC sync, operator admin tasks, and Prometheus metric scrapes |
| `garage-b-oidc-secret`  | `/cl01tl/pocket-id/oidc/garage-b` | `clientSecret`, `clientID`                   | Auto-provisioned by `pocket-id-client` subchart for OIDC SSO                          |
| `garage-ui-jwt-key`     | `/cl01tl/garage-b/jwt`            | `jwt-key.pem`                                | Session token signing for the web UI                                                  |

## Deployed Resources

| Component              | Details                                                                                              |
| ---------------------- | ---------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `110m` CPU / `120Mi` Memory                                                                          |
| **Storage Requested**  | 160Gi Total &mdash; `160Gi` (local-path)                                                             |
| **Connectivity**       | HTTPRoute via traefik-gateway (`*.b.s3.alexlebens.dev, b-ui.s3.alexlebens.dev, b.s3.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.5.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/garage-b)
- **App Sources:**
    - [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
    - [github.com/rajsinghtech/garage-operator](https://github.com/rajsinghtech/garage-operator)
    - [github.com/Noooste/garage-ui](https://github.com/Noooste/garage-ui)
    - [hub.docker.com/r/dxflrs/garage](https://hub.docker.com/r/dxflrs/garage)
    - [hub.docker.com/r/noooste/garage-ui](https://hub.docker.com/r/noooste/garage-ui)
    - [github.com/Noooste/garage-ui/tree/main/helm/garage-ui](https://github.com/Noooste/garage-ui/tree/main/helm/garage-ui)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
