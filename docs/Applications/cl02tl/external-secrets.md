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

</br>

## Notes

External Secrets Operator (ESO) automates the retrieval, decryption, and lifecycle management of sensitive credentials on `cl02tl` by synchronizing values from `cl01tl`'s [OpenBao](../cl01tl/openbao.md) instance directly into native Kubernetes `Secret` resources across all cluster namespaces.

### Key Features

- **Cross-Cluster Secret Store (`ClusterSecretStore`):** Configures an authenticated `openbao` backend pointing to `https://bao.alexlebens.dev` using Kubernetes ServiceAccount token projection (`mountPath: k8s-cl02tl`, `role: external-secrets`, `audience: openbao`). Requires VLAN 5 → VLAN 4 TCP `443` access and the `auth/k8s-cl02tl` auth mount on `cl01tl` OpenBao.
- **Declarative Synchronization (`ExternalSecret`):** Workloads define target secrets, refresh intervals, and key mappings declaratively without exposing raw secrets in Git repositories.
- **High-Availability Controller:** Runs 2 replicas with leader election enabled, `topologySpreadConstraints` (`maxSkew: 1`, `DoNotSchedule`), and a `PodDisruptionBudget` (`minAvailable: 1`) across the 3-node Raspberry Pi 4 control plane.
- **Admission Webhook & Cert-Controller:** Runs 2 `external-secrets-webhook` replicas spread across nodes (`maxSkew: 1`, `DoNotSchedule`) with a `minAvailable: 1` `PodDisruptionBudget`, alongside `cert-controller` managing TLS certificates automatically.
- **Hub-Spoke GitOps:** Automatically picked up by `application-set-cl02tl` into the `external-secrets` namespace once manifests are rendered. `serviceMonitor.enabled` is currently `false` until cross-cluster observability is rolled out.

## Deployed Resources

| Component              | Details                    |
| ---------------------- | -------------------------- |
| **Compute (Requests)** | `20m` CPU / `230Mi` Memory |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v3.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/external-secrets)
- **App Sources:**
    - [github.com/external-secrets/external-secrets](https://github.com/external-secrets/external-secrets)
    - [github.com/external-secrets/external-secrets/pkgs/container/external-secrets](https://github.com/external-secrets/external-secrets/pkgs/container/external-secrets)
    - [github.com/external-secrets/external-secrets/tree/main/deploy/charts/external-secrets](https://github.com/external-secrets/external-secrets/tree/main/deploy/charts/external-secrets)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
