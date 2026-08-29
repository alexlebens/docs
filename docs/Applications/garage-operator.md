---
title: Garage Operator
description: >-
    Automates the deployment and management of Garage, an open-source distributed S3-compatible object storage service, on Kubernetes.
icon: material/server-network
---

<h1 align="center">Garage Operator</h1>

<figure markdown="span">
  ![Garage Operator](../images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automates the deployment and management of Garage, an open-source distributed S3-compatible object storage service, on Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://garage-webui.alexlebens.dev/" class="md-button md-button--app">Garage UI</a>
</div>

</br>

## Notes

Provides a self-hosted, distributed S3-compatible object storage cluster in Kubernetes.

Backed by iSCSI storage via [Democratic CSI](./democratic-csi-synology-iscsi.md) and [Local Paths](./local-path-provisioner.md) for cluster storage. Primarily used for local S3 buckets, short-term PostgreSQL WAL archives, and backups for cluster applications provisioned through the [garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket) chart.

There is also an instance running on [ps10rp](../Hardware/Raspberry%20Pi/ps10rp.md) for "remote" backups.

## Sources

- **Version:** `v0.7.6`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/garage-operator)
- **App Sources:**
    - [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
    - [github.com/rajsinghtech/garage-operator](https://github.com/rajsinghtech/garage-operator)
    - [github.com/Noooste/garage-ui](https://github.com/Noooste/garage-ui)
    - [hub.docker.com/r/dxflrs/garage](https://hub.docker.com/r/dxflrs/garage)
    - [github.com/rajsinghtech/garage-operator/pkgs/container/garage-operator](https://github.com/rajsinghtech/garage-operator/pkgs/container/garage-operator)
    - [hub.docker.com/r/noooste/garage-ui](https://hub.docker.com/r/noooste/garage-ui)
    - [github.com/rajsinghtech/charts/tree/main/charts/garage-operator](https://github.com/rajsinghtech/charts/tree/main/charts/garage-operator)
    - [github.com/Noooste/garage-ui/tree/main/helm/garage-ui](https://github.com/Noooste/garage-ui/tree/main/helm/garage-ui)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
