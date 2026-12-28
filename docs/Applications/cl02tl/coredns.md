---
title: Coredns
description: >-
    Description for Coredns.
icon: material/application
---

<h1 align="center">Coredns</h1>

<figure markdown="span">
  ![Coredns](/images/logos/kubernetes.webp){ width="300" .no-image-shadow }
  <figcaption>Description for Coredns.</figcaption>
</figure>

</br>

## Notes

Add any specific setup, maintenance, or usage notes here.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `50m` CPU / `40Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.15.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/coredns)
- **App Sources:**
    - [github.com/coredns/coredns](https://github.com/coredns/coredns)
    - [hub.docker.com/r/coredns/coredns](https://hub.docker.com/r/coredns/coredns)
    - [github.com/coredns/helm/tree/master/charts/coredns](https://github.com/coredns/helm/tree/master/charts/coredns)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
