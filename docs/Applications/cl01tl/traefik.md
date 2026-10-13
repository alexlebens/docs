---
title: Traefik
description: >-
    Traefik (pronounced traffic) is a modern HTTP reverse proxy and load balancer that makes deploying microservices easy.
icon: simple/traefikproxy
---

<h1 align="center">Traefik</h1>

<figure markdown="span">
  ![Traefik](/images/logos/traefik.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A modern HTTP reverse proxy and load balancer that makes deploying microservices easy.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoyfvna001kwe?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Gateway for the cluster, enables external access of the web pages for both host routing and TLS.

Really want to swap it out for Cillium's built-in Gateway implementation. But it does work just fine.

## Deployed Resources

| Component         | Details                                           |
| ----------------- | ------------------------------------------------- |
| **Observability** | Blackbox Probe, ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.7.14`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/traefik)
- **App Sources:**
    - [github.com/traefik/traefik](https://github.com/traefik/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik](https://github.com/traefik/traefik-helm-chart/tree/master/traefik)
    - [github.com/traefik/traefik-helm-chart/tree/master/traefik-crds](https://github.com/traefik/traefik-helm-chart/tree/master/traefik-crds)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
