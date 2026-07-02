---
title: Reloader
description: >-
    Reloader is a Kubernetes controller that automatically triggers rollouts of workloads (like Deployments, StatefulSets, and more) whenever referenced Secrets, ConfigMaps or optionally CSI-mounted secrets are updated.
icon: material/reload
---

<h1 align="center">Reloader</h1>

<figure markdown="span">
  ![Reloader](../images/logos/reloader.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Reloader</figcaption>
</figure>

</br>

## Notes

Simple service that will ensure a restart of services if their mounted ConfigMaps change.

Used by a few apps, such as homepage where it's entirely configured by ConfigMap.

## Sources

- **Version:** `v1.4.19`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/reloader)
- **App Sources:**
    - [github.com/stakater/Reloader](https://github.com/stakater/Reloader)
    - [github.com/stakater/Reloader/tree/master/deployments/kubernetes/chart/reloader](https://github.com/stakater/Reloader/tree/master/deployments/kubernetes/chart/reloader)
