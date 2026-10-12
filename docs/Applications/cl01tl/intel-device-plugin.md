---
title: Intel Device Plugins Operator
description: >-
    Intel Device Plugins Operator manages plugins, then the GPU device plugin provides access to discrete and integrated Intel GPU device files.
icon: simple/intel
---

<h1 align="center">Intel Device Plugins Operator</h1>

<figure markdown="span">
  ![Intel Device Plugins Operator](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Manages plugins, then the GPU device plugin provides access to discrete and integrated Intel GPU device files.</figcaption>
</figure>

</br>

## Notes

Used to give pods access to host GPUs. Primarily for video and the QuickSync feature.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `50Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.37.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/intel-device-plugin)
- **App Sources:**
    - [github.com/intel/intel-device-plugins-for-kubernetes](https://github.com/intel/intel-device-plugins-for-kubernetes)
    - [github.com/intel/helm-charts/tree/main/charts/device-plugin-operator](https://github.com/intel/helm-charts/tree/main/charts/device-plugin-operator)
    - [github.com/intel/helm-charts/tree/main/charts/gpu-device-plugin](https://github.com/intel/helm-charts/tree/main/charts/gpu-device-plugin)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
