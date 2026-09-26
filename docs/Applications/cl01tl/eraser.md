---
title: Eraser
description: >-
    Eraser helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.
icon: simple/eraser
---

<h1 align="center">Eraser</h1>

<figure markdown="span">
  ![Eraser](/images/logos/eraser.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.</figcaption>
</figure>

</br>

## Notes

Removes all non-running images. This does cause a startup delay, but [Harbor](./harbor/) is configured as a generic pull through cache, so pulls for new images should be quick.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory |
| **Observability**      | ServiceMonitor           |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.4.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/eraser)
- **App Sources:**
    - [github.com/eraser-dev/eraser](https://github.com/eraser-dev/eraser)
    - [github.com/eraser-dev/eraser/pkgs/container/eraser-manager](https://github.com/eraser-dev/eraser/pkgs/container/eraser-manager)
    - [github.com/eraser-dev/eraser/tree/main/charts/eraser](https://github.com/eraser-dev/eraser/tree/main/charts/eraser)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
