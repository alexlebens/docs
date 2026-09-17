---
title: Frigate
description: >-
    NVR with realtime local object detection for IP cameras.
icon: simple/frigate
---

<h1 align="center">Frigate</h1>

<figure markdown="span">
  ![Frigate](../images/logos/frigate.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Frigate](../images/logos/frigate-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }    
  <figcaption>NVR with realtime local object detection for IP cameras.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfppwi6gttv5sd?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://frigate.alexlebens.dev" class="md-button md-button--app">Frigate</a>
</div>

</br>

## Notes

Mostly just testing out features with a small cheap camera pointed at the server rack. Uses iSCSI storage for recordings.

## Sources

- **Version:** `0.18.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/frigate)
- **App Sources:**
    - [frigate.video/](https://frigate.video/)
    - [github.com/blakeblackshear/frigate](https://github.com/blakeblackshear/frigate)
    - [github.com/blakeblackshear/frigate/pkgs/container/frigate](https://github.com/blakeblackshear/frigate/pkgs/container/frigate)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
