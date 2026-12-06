---
title: OpenBao
description: >-
    A tool for secrets management, encryption as a service, and privileged access management.
icon: simple/openbao
---

<h1 align="center">OpenBao</h1>

<figure markdown="span">
  ![OpenBao](/images/logos/openbao.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A tool for secrets management, encryption as a service, and privileged access management.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyf2gydgqo0e?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://bao.alexlebens.dev" class="md-button md-button--app">Bao</a>
</div>

</br>

## Notes

OpenBao operates as the foundational secret management and encryption-as-a-service engine for the homelab infrastructure. It provides centralized storage for sensitive application tokens, database credentials, encryption keys, and S3 credentials, acting as the primary root-of-trust across the `cl01tl` Kubernetes cluster.

### Key Features

- **High Availability & Raft Storage:** Deployed as a 3-node HA cluster utilizing Integrated Raft storage backed by high-performance Ceph block storage (`ceph-block`), with internal TLS 1.3 (`openbao-tls` issued by an internal `cert-manager` CA) and `tls_auto_reload` securing API and Raft peer traffic.
- **Automated Shamir Unsealing:** Auto-unsealed across nodes via three independent `vault-unseal` deployments managing Shamir shards (threshold 3 of 5), spread 1-per-worker via `podAntiAffinity` (`app.kubernetes.io/component: unseal`) with `tolerationSeconds: 30`.
- **Cluster-Wide Secret Delivery:** Exposes a KV v2 secrets engine (`secret/`) consumed by workloads via the External Secrets Operator (`ClusterSecretStore: openbao`) and Secrets Store CSI Driver.
- **Multi-Tier Scheduled Backups:** Daily automated snapshot agent (`0 4 * * *`) pushing snapshots to Garage S3 Tier A (`s3://openbao-backups`), with secondary offsite S3 replications to Raspberry Pi (Tier C) and Backblaze B2 (Tier D).
- **Authentication Engines:** Integrated with Pocket ID via native OIDC SSO for web UI access, alongside Kubernetes ServiceAccount authentication for automated workload secret injection.
- **Observability:** Monitored with Prometheus metrics (`/v1/sys/metrics`), ServiceMonitor telemetry, Grafana platform dashboard, and synthetic external health probes via Prometheus Blackbox exporter (`common-helpers`) at `https://bao.alexlebens.dev`.

### Architecture & Secret Delivery

Workloads across the cluster access secrets through two primary integration paths:

- **[External Secrets Operator](./external-secrets.md):** Continuously reconciles secrets from OpenBao into native Kubernetes `Secret` resources for declarative environment and volume injection.
- **[Secrets Store CSI Driver](./secrets-store-csi-driver.md):** Mounts secret objects directly into container volumes from OpenBao at pod startup, avoiding persistent storage of sensitive plaintext tokens in etcd.

## Deployed Resources

| Component              | Details                                              |
| ---------------------- | ---------------------------------------------------- |
| **Compute (Requests)** | `113m` CPU / `190Mi` Memory                          |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                 |
| **Connectivity**       | HTTPRoute via traefik-gateway (`bao.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard    |

## Schedules & Backups

| Job Type                  | Schedule     |
| ------------------------- | ------------ |
| Openbao Tasks             | `0 4 * * *`  |
| S3 Backups (Backblaze B2) | `5 2 * * 3`  |
| S3 Backups (Raspberry Pi) | `35 2 * * 3` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [OpenBao SSH Certificate Authority](../../Guides/OpenBao/bao-ssh-ca.md)
- [Using Secret Store CSI with OpenBao](../../Guides/OpenBao/secret-store-csi.md)

## Sources

- **Version:** `2.7.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/openbao)
- **App Sources:**
    - [github.com/openbao/openbao](https://github.com/openbao/openbao)
    - [github.com/lrstanley/vault-unseal](https://github.com/lrstanley/vault-unseal)
    - [quay.io/repository/openbao/openbao?tab=tags](https://quay.io/repository/openbao/openbao?tab=tags)
    - [quay.io/repository/openbao/openbao-csi-provider?tab=tags](https://quay.io/repository/openbao/openbao-csi-provider?tab=tags)
    - [github.com/openbao/openbao-snapshot-agent/pkgs/container/openbao-snapshot-agent](https://github.com/openbao/openbao-snapshot-agent/pkgs/container/openbao-snapshot-agent)
    - [github.com/lrstanley/vault-unseal/pkgs/container/vault-unseal](https://github.com/lrstanley/vault-unseal/pkgs/container/vault-unseal)
    - [github.com/openbao/openbao-helm/tree/main/charts/openbao](https://github.com/openbao/openbao-helm/tree/main/charts/openbao)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
