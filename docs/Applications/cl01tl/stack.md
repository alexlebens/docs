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

[App of Apps](https://argo-cd.readthedocs.io/en/stable/operator-manual/declarative-setup/#app-of-apps) Application to manage deployments through [ArgoCD](./argocd).

Be very, very careful making changes. Consider this the 'root' for all deployments.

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
