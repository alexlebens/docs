---
title: Actual
description: >-
    Actual Budget is a super fast and privacy-focused app for managing finances.
icon: simple/actualbudget
---

<h1 align="center">Actual Budget</h1>

<figure markdown="span">
  ![Actual](/images/logos/actual-budget.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A super fast and privacy-focused app for managing finances.</figcaption>
</figure>

<div align="center">
  <a href="https://actual.alexlebens.dev" class="md-button md-button--app">Actual</a>
</div>

</br>

## Notes

Currently unused, need to set up bank integration or some other for of automation.

## Deployed Resources

| Component              | Details                                                 |
| ---------------------- | ------------------------------------------------------- |
| **Compute (Requests)** | `25m` CPU / `50Mi` Memory                               |
| **Storage Requested**  | 2Gi Total &mdash; `2Gi` (ceph-block)                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`actual.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                    |
| **Observability**      | Blackbox Probe                                          |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 7 * * *`  |
| VolSync Backups | `30 10 * * 0` |
| VolSync Backups | `30 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `26.9.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/actual)
- **App Sources:**
    - [github.com/actualbudget/actual](https://github.com/actualbudget/actual)
    - [github.com/sakowicz/actual-budget-prometheus-exporter](https://github.com/sakowicz/actual-budget-prometheus-exporter)
    - [github.com/actualbudget/actual/pkgs/container/actual](https://github.com/actualbudget/actual/pkgs/container/actual)
    - [hub.docker.com/r/sakowicz/actual-budget-prometheus-exporter](https://hub.docker.com/r/sakowicz/actual-budget-prometheus-exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
