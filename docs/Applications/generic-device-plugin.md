---
title: Generic Device Plugin
description: >-
    Generic Device Plugin enables allocating generic Linux devices, such as serial devices, the FUSE device, or video cameras, to Kubernetes Pods.
icon: material/network
---

<h1 align="center">Generic Device Plugin</h1>

<figure markdown="span">
  ![Generic Device Plugin](../images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Enables allocating generic Linux devices, such as serial devices, the FUSE device, or video cameras, to Kubernetes Pods.</figcaption>
</figure>

</br>

## Notes

Plugin used to give devices to pods, specifically tun devices for networking.

Used by recommendation in [Tailscale Docs](https://docs.siderolabs.com/kubernetes-guides/advanced-guides/device-plugins).

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/generic-device-plugin)
- **App Sources:**
    - [github.com/squat/generic-device-plugin](https://github.com/squat/generic-device-plugin)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/generic-device-plugin](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/generic-device-plugin)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
