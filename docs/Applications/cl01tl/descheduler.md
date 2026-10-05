---
title: Descheduler
description: >-
    Descheduler, based on its policy, finds pods that can be moved and evicts them.
icon: material/wrench-clock
---

<h1 align="center">Descheduler</h1>

<figure markdown="span">
  ![Descheduler](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Based on its policy, finds pods that can be moved and evicts them.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyeob70fqiof?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Automated service that balances pods across the nodes according to configuration.

Mostly used to balance number of pods. Current limit is set to 200 which is nearly twice the defaults, but this can sometimes be met during reboots during upgrades as pods are evicted. Then this will balance out one all nodes are healthy again.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory          |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `vv0.37.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/descheduler)
- **App Sources:**
    - [github.com/kubernetes-sigs/descheduler](https://github.com/kubernetes-sigs/descheduler)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fdescheduler%2Fdescheduler](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fdescheduler%2Fdescheduler)
    - [github.com/kubernetes-sigs/descheduler/tree/master/charts/descheduler](https://github.com/kubernetes-sigs/descheduler/tree/master/charts/descheduler)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
