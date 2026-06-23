---
title: Eraser
description: >-
    Eraser helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.
icon: simple/eraser
---

<h1 align="center">Eraser</h1>

<figure markdown="span">
  ![Eraser](../images/logos/eraser.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Helps Kubernetes admins remove a list of non-running images from all Kubernetes nodes in a cluster.</figcaption>
</figure>

</br>

## Notes

Removes all non-running images. This does cause a startup delay, but [Harbor](./harbor/) is configured as a generic pull through cache, so pulls for new images should be quick.

## Sources

- **Version:** `v1.4.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/eraser)
- **App Sources:**
    - [github.com/eraser-dev/eraser](https://github.com/eraser-dev/eraser)
    - [github.com/eraser-dev/eraser/pkgs/container/eraser-manager](https://github.com/eraser-dev/eraser/pkgs/container/eraser-manager)
    - [github.com/open-telemetry/opentelemetry-collector-releases/pkgs/container/opentelemetry-collector-releases%2Fopentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector-releases/pkgs/container/opentelemetry-collector-releases%2Fopentelemetry-collector)
    - [github.com/eraser-dev/eraser/tree/main/charts/eraser](https://github.com/eraser-dev/eraser/tree/main/charts/eraser)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
