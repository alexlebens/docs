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

Actual Budget provides a private, self-hosted financial management and envelope budgeting platform for tracking accounts, balances, and transactions.

I'm using [SimpleFIN](https://beta-bridge.simplefin.org/) to setup bank sync. While not as pretty as something like Quicken, it is selfhosted and cheaper to pay SimpleFIN. Plus I have metrics and maybe setup alerts or other kinds of connections with that.

### Key Architecture & Features

- **Envelope Budgeting & Account Tracking**: Manages personal financial accounts across checking, savings, and investment accounts with zero-based envelope budgeting.
- **Authentication & SSO**: Integrated with [Pocket ID](./pocket-id-operator/) via OpenID Connect (OIDC) for single sign-on.
- **State Storage**: Persistent application data stored on a 2Gi `ceph-block` PVC mounted at `/data`.
- **Multi-Tier Backups**: Automated VolSync snapshot pipeline replicating budget files to local storage (Tier A daily), Synology NAS (Tier C weekly), and Backblaze B2 (Tier D weekly).
- **Observability & Metrics**: Runs a companion [actual-budget-prometheus-exporter](https://github.com/sakowicz/actual-budget-prometheus-exporter) sidecar scraped every 6h by Prometheus via a `ServiceMonitor`, powering a custom Grafana dashboard tracking account balances, transaction volume, and category breakdowns.

## Deployed Resources

| Component              | Details                                                 |
| ---------------------- | ------------------------------------------------------- |
| **Compute (Requests)** | `26m` CPU / `140Mi` Memory                              |
| **Storage Requested**  | 2Gi Total &mdash; `2Gi` (ceph-block)                    |
| **Connectivity**       | HTTPRoute via traefik-gateway (`actual.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                    |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard       |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 10 * * 0` |
| VolSync Backups | `30 7 * * *`  |
| VolSync Backups | `30 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `26.10.0`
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
