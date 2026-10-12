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

Retrieved by either [External Secrets](./external-secrets/) or [Secrets CSI](./secrets-store-csi-driver.md) for making them available in cluster.

Can store other secrets, but primarily used for cluster secrets.

And by 'secrets' this means passwords, keys, etc, that are confidential and non-public.

Very, _very_ important not to lose data. Very backed up and very tested to restore.

## Deployed Resources

| Component              | Details                                                                 |
| ---------------------- | ----------------------------------------------------------------------- |
| **Compute (Requests)** | `74m` CPU / `180Mi` Memory                                              |
| **Storage Requested**  | 101Gi Total &mdash; `1Gi` (ceph-block), `100Gi` (synology-iscsi-delete) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`bao.alexlebens.dev`)                    |
| **Authentication**     | Pocket ID (OIDC SSO)                                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                       |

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

- **Version:** `v2.7.1`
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
