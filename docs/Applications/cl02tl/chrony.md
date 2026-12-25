---
title: Chrony
description: Authoritative local NTP/NTS time server with cert-manager TLS certificates on cl02tl
icon: material/wrench-clock
---

<h1 align="center">Chrony</h1>

<figure markdown="span">
  ![Chrony](/images/logos/chrony.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Chrony](/images/logos/chrony-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Authoritative local NTP/NTS time server on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

Chrony provides stateless NTP and Network Time Security (NTS) time synchronization for local LAN subnets, servers, and Kubernetes nodes from `cl02tl` via BGP LoadBalancer IP `10.237.0.31`.

Runs directly as `chronyd -d -x -f /etc/chrony/chrony.conf` so host node clocks remain managed by Talos `timed` without requiring `CAP_SYS_TIME`.

### Key Features

- **NTP & NTS Serving:** Exposes `123/udp` (NTP) and `4460/tcp` (NTS-KE) on BGP LoadBalancer IP `10.237.0.31` with upstream NTS peers `time.cloudflare.com` and `ptbtime1.ptb.de`.
- **Automated TLS via Cert-Manager:** Provisions `Certificate/chrony-tls` with SANs `ntp.alexlebens.dev` and `ntp-cl02tl.alexlebens.dev` from `ClusterIssuer/letsencrypt-issuer`; `reloader.stakater.com/auto: "true"` automatically rolls the pod on certificate renewal.
- **Multi-Replica NTS Consistency:** Runs with `replicas: 2` spread across nodes via `topologySpreadConstraints`. All replicas mount a shared read-only `ntskeys` file synced from OpenBao (`/cl02tl/chrony/ntskeys`) via [External Secrets](./external-secrets.md) with `ntsrotate 0`, ensuring NTS-KE (`4460/tcp`) cookies and NTP (`123/udp`) packets work seamlessly regardless of which pod handles each step.
- **Hardened Non-Root Deployment:** Runs with `runAsNonRoot: true` (UID `100` / GID `101`), `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp, and `capabilities.drop: [ALL]` with only `NET_BIND_SERVICE` added for privileged ports.
- **Temporary DNS:** Currently served by temporary `DNSEndpoint` records in `cl01tl`'s `external-dns` pointing `ntp.alexlebens.dev` and `ntp-cl02tl.alexlebens.dev` to `10.237.0.31` until `cl02tl`'s `external-dns` is deployed.

## Deployed Resources

| Component              | Details                                                                           |
| ---------------------- | --------------------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `40Mi` Memory (2 replicas × `5m` / `20Mi`)                            |
| **Connectivity**       | BGP LoadBalancer `10.237.0.31` (`123/udp` NTP, `4460/tcp` NTS-KE)                 |
| **TLS Certificate**    | `Certificate/chrony-tls` (`ntp.alexlebens.dev`, `ntp-cl02tl.alexlebens.dev`)      |
| **Secrets**            | `ExternalSecret/chrony-nts-keys` (`/cl02tl/chrony/ntskeys`)                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `4.6.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/chrony)
- **App Sources:**
    - [github.com/dockur/chrony](https://github.com/dockur/chrony)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
