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

Very fast and declarative config DNS with built-in ad blocking. Forward's alexlebens.dev to PowerDNS which is updated by [External-DNS](./external-dns.md) for dynamic and hands off DNS management of local names.

Deployments in cluster, on RaspberryPis, and the [PiBox](../../Hardware/Raspberry%20Pi/ps10rp). Cluster and Tailscale use the cluster endpoint, clients use the RaspberyPis, and home network used the PiBox.

Serves standard DNS (port 53), DNS-over-TLS (port 853), and DNS-over-HTTPS (port 443) using automated Let's Encrypt TLS certificates. Upstream queries use DNS over TLS to Cloudflare with aggressive ad and tracking blocking.

## Deployed Resources

| Component              | Details                                                |
| ---------------------- | ------------------------------------------------------ |
| **Compute (Requests)** | `86m` CPU / `715Mi` Memory                             |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                   |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache               |
| **Observability**      | ServiceMonitor, Grafana Dashboards (Blocky & PowerDNS) |

## Schedules & Backups

| Job Type     | Schedule        |
| ------------ | --------------- |
| Blocky Tasks | `0 25 15 * * *` |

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
