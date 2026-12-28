---
title: Cilium
description: >-
    Description for Cilium.
icon: material/application
---

<h1 align="center">Cilium</h1>

<figure markdown="span">
  ![Cilium](/images/logos/kubernetes.webp){ width="300" .no-image-shadow }
  <figcaption>Description for Cilium.</figcaption>
</figure>

</br>

## Notes

Add any specific setup, maintenance, or usage notes here.

## Deployed Resources

| Component              | Details                    |
| ---------------------- | -------------------------- |
| **Compute (Requests)** | `100m` CPU / `10Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.20.6`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/cilium)
- **App Sources:**
    - [github.com/cilium/cilium](https://github.com/cilium/cilium)
    - [github.com/cilium/cilium/tree/main/install/kubernetes/cilium](https://github.com/cilium/cilium/tree/main/install/kubernetes/cilium)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
