---
title: External Secrets Operator
description: >-
    External Secrets Operator integrates external secret management systems like OpenBao with Kubernetes.
icon: material/key-chain
---

<h1 align="center">External Secrets Operator</h1>

<figure markdown="span">
  ![External Secrets Operator](/images/logos/external-secrets.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Kubernetes operator synchronizing secrets from OpenBao into native Kubernetes Secrets.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyeqtx8agw0c?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

External Secrets Operator (ESO) automates the retrieval, decryption, and lifecycle management of sensitive credentials by synchronizing values from [OpenBao](./openbao.md) directly into native Kubernetes `Secret` resources across all cluster namespaces.

### Architecture & Key Features

- **Cluster-Wide Secret Store (`ClusterSecretStore`):** Configures an authenticated `openbao` backend pointing to `http://openbao-internal.openbao:8200` using Kubernetes ServiceAccount token projection (`role: external-secrets`, `audience: openbao`).
- **Declarative Synchronization (`ExternalSecret`):** Workloads define target secrets, refresh intervals, and key mappings declaratively without exposing raw secrets in Git repositories.
- **High-Availability Controller:** Runs 3 replicas with leader election enabled and a `PodDisruptionBudget` (`minAvailable: 1`) to ensure uninterrupted secret reconciliation.
- **Admission Webhook & Cert-Controller:** Validates `ExternalSecret` and `SecretStore` CRDs dynamically while managing TLS certificates automatically.
- **Observability:** Scraped via `ServiceMonitor` with Prometheus metrics exposed on the [External Secrets Grafana Dashboard](https://grafana.alexlebens.dev/goto/bfoyeqtx8agw0c?orgId=1), monitoring reconciliation durations, sync errors, and active worker counts.

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `7m` CPU / `140Mi` Memory (`5m`/`50Mi` core, `1m`/`30Mi` webhook, `1m`/`60Mi` cert-ctrl) |
| **Replication & HA**   | 3 Replicas (Leader Election + PDB `minAvailable: 1`)                                     |
| **Integrations**       | OpenBao (`ClusterSecretStore/openbao`)                                                   |
| **Observability**      | ServiceMonitor, Grafana Dashboard (`external-secrets`)                                   |

## Schedules & Backups

_No automated backup schedules configured for this application (stateless operator; persistent secrets reside in OpenBao)._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.11.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/external-secrets)
- **App Sources:**
    - [github.com/external-secrets/external-secrets](https://github.com/external-secrets/external-secrets)
    - [github.com/external-secrets/external-secrets/pkgs/container/external-secrets](https://github.com/external-secrets/external-secrets/pkgs/container/external-secrets)
    - [github.com/external-secrets/external-secrets/tree/main/deploy/charts/external-secrets](https://github.com/external-secrets/external-secrets/tree/main/deploy/charts/external-secrets)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
