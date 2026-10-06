---
title: ExternalDNS
description: >-
    ExternalDNS synchronizes exposed Kubernetes Services and Ingresses with DNS providers.
icon: material/dns
---

<h1 align="center">ExternalDNS</h1>

<figure markdown="span">
  ![ExternalDNS](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Synchronizes exposed Kubernetes Services and Ingresses with DNS providers.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyep9zbnksga?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

ExternalDNS automatically synchronizes exposed Kubernetes Services, Gateway API HTTPRoutes, Traefik IngressRoutes, and custom `DNSEndpoint` CRDs with multiple internal and network-level DNS providers.

### Key Architecture & Features

- **Multi-Provider High-Availability Sync:** Runs four parallel synchronizers to maintain authoritative DNS records across the homelab infrastructure:
    - **UniFi Webhook (`external-dns-unifi`):** Syncs hostnames directly to the UniFi Gateway (`https://192.168.1.1`) via the `external-dns-unifi-webhook` sidecar.
    - **In-Cluster PowerDNS (`external-dns-pdns-cluster`):** Pushes records to the internal PowerDNS instance backing [Blocky](./blocky.md) (`http://powerdns.blocky:8081`).
    - **Secondary Pi PowerDNS (`external-dns-pdns-ps08rp`):** Pushes records to the auxiliary DNS resolver on Raspberry Pi `ps08rp` (`10.232.1.51`).
    - **Tertiary Pi PowerDNS (`external-dns-pdns-ps09rp`):** Pushes records to the auxiliary DNS resolver on Raspberry Pi `ps09rp` (`10.232.1.52`).
- **Discovery Sources:** Listens for DNS endpoint definitions from `crd`, `gateway-httproute`, `service`, `traefik-proxy`, and static `DNSEndpoint` templates.
- **TXT Ownership & Registry:** Uses `txtPrefix: k8s.` and `txtOwnerId: default` with `policy: sync` to safely manage DNS lifecycle and ensure stale endpoints are cleaned up automatically without overwriting manual DNS entries.
- **Domain Filtering:** Restricted to managing records within the `alexlebens.dev` domain zone.
- **Observability:** Prometheus metrics scraped every 5 minutes across all four deployments via `ServiceMonitor`, with comprehensive metrics visualized on the [ExternalDNS Grafana Dashboard](https://grafana.alexlebens.dev/goto/ffoyep9zbnksga?orgId=1).

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `4m` CPU / `320Mi` Memory (`1m`/`80Mi` across 4 instances)                                |
| **Integrations**       | UniFi Gateway, PowerDNS (Local Cluster, `ps08rp`, `ps09rp`), ExternalSecrets (OpenBao)    |
| **Observability**      | ServiceMonitors, Grafana Dashboard (`external-dns`)                                      |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.23.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/external-dns)
- **App Sources:**
    - [github.com/kubernetes-sigs/external-dns](https://github.com/kubernetes-sigs/external-dns)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fexternal-dns%2Fexternal-dns](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fexternal-dns%2Fexternal-dns)
    - [github.com/kashalls/external-dns-unifi-webhook](https://github.com/kashalls/external-dns-unifi-webhook)
    - [github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns](https://github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
