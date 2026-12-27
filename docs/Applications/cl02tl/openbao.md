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
  <a href="https://cl02tl.bao.alexlebens.dev" class="md-button md-button--app">Cl02Tl</a>
</div>

</br>

## Notes

OpenBao runs as a standalone 3-node HA Raft cluster on `cl02tl` to provide out-of-band secrets management and serve as the transit auto-unseal target (`transit/autounseal-cl01tl`) for `cl01tl`'s [OpenBao](../cl01tl/openbao.md). Keeping it independent of `cl01tl` avoids cross-cluster Raft coupling and circular startup dependencies.

### Key Features

- **High Availability & Raft Storage:** Deployed as a 3-node HA StatefulSet (`openbao-0`, `openbao-1`, `openbao-2`) backed by 3 static `hostPath` `PersistentVolume`s (`/var/openbao`, `storageClassName: openbao-local`, `1Gi` each) pinned 1-per-node (`talos-cm7-qxj`, `talos-vn5-68c`, `talos-lwc-dyj`). A `fix-permissions` initContainer (`chown -R 100:1000 /openbao/data` with `CHOWN`, `DAC_OVERRIDE`, and `FOWNER`) ensures ownership on both initial creation and subsequent restarts (when `/openbao/data/raft` is mode `0700`) because kubelet does not apply `fsGroup` to `hostPath` volumes.
- **Manual Shamir Unseal:** Uses Shamir secret sharing (5 shares, threshold 3) with unseal keys and root token stored offline outside both clusters. No automated `vault-unseal` deployments run on `cl02tl`.
- **Authentication:** Integrated with `cl01tl`'s [Pocket ID](../cl01tl/pocket-id-operator.md) via native OIDC SSO (`OpenBao (cl02tl)` client `905A4C6E-E851-4F9B-AFC2-04DF0E99FA25`, credentials stored at `/cl02tl/pocket-id/oidc/openbao`, restricted to `platform-admin`), with break-glass token login if `cl01tl` is unreachable.
- **Internal TLS & Gateway Exposure:** Secured end-to-end with TLS 1.3 (`openbao-tls` issued by an internal `cert-manager` CA) and `tls_auto_reload` for API and Raft peer traffic. Exposed at `https://cl02tl.bao.alexlebens.dev` through `cl02tl`'s [Traefik](./traefik.md) `traefik-gateway` using dedicated `web-bao` / `websecure-bao` listeners (`*.bao.alexlebens.dev`, `websecure-dev-bao-gateway-cert`) and a `BackendTLSPolicy` validating `openbao-active.openbao.svc`.
- **Scheduled Raft Snapshots:** Daily automated snapshot agent (`15 4 * * *`) pushes Raft snapshots to a dedicated Tier A Garage S3 bucket (`s3://openbao-cl02tl-backups` on `a.s3.alexlebens.dev`), provisioned via `tofu/buckets` with credentials synced from `cl01tl` OpenBao via [External Secrets](./external-secrets.md).
- **Observability:** Exports Prometheus telemetry scraped via `ServiceMonitor` (forwarded to `cl01tl` Thanos Receive by [Alloy](./alloy.md)) and an external synthetic health probe via `common-helpers` at `https://cl02tl.bao.alexlebens.dev`.

## Deployed Resources

| Component              | Details                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `165m` CPU / `346Mi` Memory (3× server pods + snapshot agent; `fix-permissions` init)   |
| **Storage Requested**  | `3Gi` Total &mdash; 3× `1Gi` static local PVs (`openbao-local`, `/var/openbao`)         |
| **Connectivity**       | HTTPRoute via traefik-gateway (`cl02tl.bao.alexlebens.dev`, `BackendTLSPolicy` TLS 1.3) |
| **Authentication**     | Pocket ID (OIDC SSO, `openbao-cl02tl` client) + break-glass token                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                          |

## Schedules & Backups

| Job Type      | Schedule     |
| ------------- | ------------ |
| Openbao Tasks | `15 4 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Guides

- [OpenBao CLI Multi-Cluster Authentication](../../Guides/OpenBao/bao-cli-auth.md)
- [OpenBao SSH Certificate Authority](../../Guides/OpenBao/bao-ssh-ca.md)
- [Using Secret Store CSI with OpenBao](../../Guides/OpenBao/secret-store-csi.md)

## Sources

- **Version:** `2.7.4`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/openbao)
- **App Sources:**
    - [github.com/openbao/openbao](https://github.com/openbao/openbao)
    - [quay.io/repository/openbao/openbao?tab=tags](https://quay.io/repository/openbao/openbao?tab=tags)
    - [github.com/openbao/openbao-snapshot-agent/pkgs/container/openbao-snapshot-agent](https://github.com/openbao/openbao-snapshot-agent/pkgs/container/openbao-snapshot-agent)
    - [github.com/openbao/openbao-helm/tree/main/charts/openbao](https://github.com/openbao/openbao-helm/tree/main/charts/openbao)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
