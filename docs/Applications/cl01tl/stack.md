---
title: Stack
description: >-
    App of Apps Chart to deploy infrastructure by ArgoCD.
icon: simple/argo
---

<h1 align="center">Stack</h1>

<figure markdown="span">
  ![Stack](/images/logos/argo-cd.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>App of Apps Chart to deploy infrastructure by ArgoCD.</figcaption>
</figure>

</br>

## Notes

Root [App of Apps](https://argo-cd.readthedocs.io/en/stable/operator-manual/declarative-setup/#app-of-apps) application managing cluster deployments through [ArgoCD](./argocd.md).

### Key Features

- **App-of-Apps Pattern:** Orchestrates foundational cluster applications and infrastructure components declaratively.
- **ApplicationSet Automation:** Discovers and synchronizes homelab Helm charts from the Git repository.
- **GitOps Root:** Serves as the central entry point for all deployment reconciliation on `cl01tl`.

## Schedules & Backups

| Job Type    | Schedule    |
| ----------- | ----------- |
| Stack Tasks | `0 3 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/stack)
- **App Sources:**
    - [github.com/argoproj/argo-cd](https://github.com/argoproj/argo-cd)
    - [gitea.alexlebens.dev/alexlebens/infrastructure](https://gitea.alexlebens.dev/alexlebens/infrastructure)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
