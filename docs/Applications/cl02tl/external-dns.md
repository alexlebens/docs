---
title: External DNS
description: >-
    ExternalDNS synchronizes exposed Kubernetes Services and Gateway HTTPRoutes with PowerDNS and UniFi DNS providers on cl02tl.
icon: material/dns
---

<h1 align="center">External DNS</h1>

<figure markdown="span">
  ![External DNS](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Multi-target DNS automation syncing <code>cl02tl</code> routes and services with <code>txtOwnerId: cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

ExternalDNS watches `gateway-httproute` and `service` resources on `cl02tl` and synchronizes records to all authoritative DNS backends using `txtOwnerId: cl02tl` (keeping `cl01tl`-managed records such as `cl02tl`, `cl02tl-api`, `cl02tl-endpoint`, and `talos-*` owned by `cl01tl`).

### Sync Targets

- **`external-dns-pdns-cluster`**: Local `cl02tl` PowerDNS (`http://powerdns.blocky.svc.cluster.local:8081`).
- **`external-dns-pdns-cl01tl`**: `cl01tl` PowerDNS API LoadBalancer (`http://10.234.0.34:8081`).
- **`external-dns-pdns-ps08rp`**: `ps08rp` PowerDNS (`http://10.232.1.51:8081`).
- **`external-dns-pdns-ps09rp`**: `ps09rp` PowerDNS (`http://10.232.1.52:8081`).
- **`external-dns-unifi`**: UDM-Pro UniFi DNS webhook (`https://192.168.1.1`).

## Deployed Resources

| Component              | Details                                                                           |
| ---------------------- | --------------------------------------------------------------------------------- |
| **Compute (Requests)** | `25m` CPU / `410Mi` Memory (5 instances)                                          |
| **Sources**            | `gateway-httproute`, `service`                                                    |
| **Ownership**          | `txtOwnerId: cl02tl`, `txtPrefix: k8s.`                                           |
| **Secrets**            | `/cl02tl/powerdns/key`, `/cl02tl/unifi/key`                                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.24.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/external-dns)
- **App Sources:**
    - [github.com/kubernetes-sigs/external-dns](https://github.com/kubernetes-sigs/external-dns)
    - [github.com/kashalls/external-dns-unifi-webhook](https://github.com/kashalls/external-dns-unifi-webhook)
    - [github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns](https://github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
