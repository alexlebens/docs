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

Makes DNS entries of Kubernetes resources into an external DNS provider.

[Blocky](./blocky) is configured to use PowerDNS which can be updated by this app for dynamic and automated updates. It does seem like a complex DNS chain where it goes CoreDNS > Blocky > PowerDNS just to automatically manage names. But it works.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `4m` CPU / `320Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.23.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/external-dns)
- **App Sources:**
    - [github.com/kubernetes-sigs/external-dns](https://github.com/kubernetes-sigs/external-dns)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fexternal-dns%2Fexternal-dns](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fexternal-dns%2Fexternal-dns)
    - [github.com/kashalls/external-dns-unifi-webhook](https://github.com/kashalls/external-dns-unifi-webhook)
    - [github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns](https://github.com/kubernetes-sigs/external-dns/tree/master/charts/external-dns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
