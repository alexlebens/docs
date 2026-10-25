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

Intel Device Plugins Operator manages the lifecycle and deployment of Intel hardware accelerator plugins across Kubernetes nodes, exposing integrated and discrete GPU devices as schedulable cluster resources.

Used to give pods access to host GPUs. Primarily for hardware-accelerated video transcoding and machine learning inference via Intel QuickSync.

### Key Features

- **Hardware Acceleration Pass-Through:** Exposes host Intel GPU resources (`gpu.intel.com/i915`) directly to cluster workloads without requiring elevated privileged containers.
- **Shared Device Virtualization:** Configured with `sharedDevNum: 10`, allowing up to 10 separate client containers to share fractional access to the same physical GPU device simultaneously.
- **Workload Acceleration:** Powers hardware-accelerated media transcoding for [Plex](./plex.md) and [Jellyfin](./jellyfin.md), as well as OpenVINO computer vision inference for [Immich](./immich.md).
- **DaemonSet Management:** Operator automatically provisions and reconciles GPU device plugin DaemonSets on matching Talos Linux nodes featuring Intel graphics hardware.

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
