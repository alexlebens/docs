---
title: Garage
description: >-
    Garage is an S3-compatible distributed object storage service designed for self-hosting at a small-to-medium scale.
icon: material/nas
---

<h1 align="center">Garage</h1>

<figure markdown="span">
  ![Garage](../images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An S3-compatible distributed object storage service designed for self-hosting at a small-to-medium scale.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/dfoyerw6lqfwgf?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://garage-s3.alexlebens.net" class="md-button md-button--app">Garage S3</a>
  <a href="https://garage-webui.alexlebens.net" class="md-button md-button--app">Garage Webui</a>
</div>

</br>

## Notes

Considering moving to the [operator](https://github.com/rajsinghtech/garage-operator), but currently deploys as chart.

Backing storage comes from [Democratic CSI](./democratic-csi-synology-iscsi).

Primary endpoint for most S3 targets, alongside PiBox and Backblaze B2.

[Rclone](./rclone) handles any kind of syncing to the other endpoints as needed.

## Sources

- **Version:** `v2.3.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/garage)
- **App Sources:**
    - [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
    - [github.com/khairul169/garage-webui](https://github.com/khairul169/garage-webui)
    - [hub.docker.com/r/dxflrs/garage](https://hub.docker.com/r/dxflrs/garage)
    - [hub.docker.com/r/khairul169/garage-webui](https://hub.docker.com/r/khairul169/garage-webui)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
