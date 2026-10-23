---
title: Blocky
description: >-
    Blocky is a DNS proxy and ad-blocker for the local network written in Go with following features.
icon: simple/adblock
---

<h1 align="center">Blocky</h1>

<figure markdown="span">
  ![Blocky](/images/logos/blocky.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A DNS proxy and ad-blocker for the local network written in Go with following features.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyc26stfwn4b?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Very fast and declarative DNS proxy and ad-blocker written in Go with caching and upstream DoT. Queries for `alexlebens.dev` forward to an authoritative PowerDNS instance backed by PostgreSQL, automatically synchronized by [ExternalDNS](./external-dns.md) for dynamic, hands-off local name resolution.

Deployments run in-cluster (`cl01tl`), on Raspberry Pis ([ps08rp](../ps08rp/blocky.md), [ps09rp](../ps09rp/blocky.md)), and on the [PiBox ([ps10rp](../ps10rp/blocky.md))](../../Hardware/Raspberry%20Pi/ps10rp.md). In-cluster workloads and Tailscale clients route to the cluster endpoint, internal LAN clients use the Raspberry Pis, and the home edge network resolves via the PiBox.

Serves standard DNS (port 53 UDP/TCP), DNS-over-TLS (port 853), and DNS-over-HTTPS (port 443) using automated Let's Encrypt TLS certificates. Upstream queries use DNS-over-TLS to Cloudflare with aggressive ad and tracking blocking.

### Key Architecture & Features

- **High-Availability DNS Proxy:** Runs 3 replicas with rolling update strategy and Cilium LoadBalancer IPAM (`10.234.0.32`), exposed over Tailscale (`tailscale.com/expose: "true"`) with automated Let's Encrypt TLS certificates (`blocky-tls`).
- **PowerDNS Authoritative Backend:** Bundles 3 replicas of PowerDNS (`pdns-auth-51`) handling the `alexlebens.dev` zone and API integration for automated record creation.
- **Dedicated PostgreSQL Database:** Powered by CloudNativePG (`powerdns-postgresql-18-cluster`) with Barman object store backups (`0 25 15 * * *`) scheduled to S3.
- **Distributed Caching:** Backed by a Valkey instance with Prometheus metrics exporter for query acceleration and deduplication.
- **Multi-Protocol Serving:** Full support for plaintext DNS (port 53), DoT (port 853), and DoH (port 443) with query logging, caching metrics, and blackbox monitoring.

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `46m` CPU / `259Mi` Memory                                                           |
| **Storage Requested**  | 13Gi Total &mdash; `1Gi` (ceph-block / Valkey) + `12Gi` (local-path / CloudNativePG) |
| **Connectivity**       | LoadBalancer (`10.234.0.32`), Ports 53 (TCP/UDP), 853 (DoT), 443 (DoH)               |
| **Database / Cache**   | CloudNativePG (PostgreSQL 18), Valkey Cache                                          |
| **Observability**      | ServiceMonitor (Blocky, PowerDNS, Valkey), Grafana Dashboards                        |

## Schedules & Backups

| Job Type         | Schedule        |
| ---------------- | --------------- |
| Postgres Backups | `0 25 15 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.35.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/blocky)
- **App Sources:**
    - [github.com/0xERR0R/blocky](https://github.com/0xERR0R/blocky)
    - [github.com/PowerDNS/pdns](https://github.com/PowerDNS/pdns)
    - [github.com/0xERR0R/blocky/pkgs/container/blocky](https://github.com/0xERR0R/blocky/pkgs/container/blocky)
    - [hub.docker.com/r/powerdns/pdns-auth-51](https://hub.docker.com/r/powerdns/pdns-auth-51)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
