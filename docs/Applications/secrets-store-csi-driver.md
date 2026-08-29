---
title: Secrets Store CSI driver
description: >-
    Secrets Store CSI driver for Kubernetes secrets - Integrates secrets stores with Kubernetes via a CSI volume.
icon: simple/kubernetes
---

<h1 align="center">Secrets Store CSI driver</h1>

<figure markdown="span">
  ![Secrets Store CSI driver](../images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Integrates secrets stores with Kubernetes via a CSI volume.</figcaption>
</figure>

</br>

## Notes

Provides a way to mount secrets from an external provider into a pod.

Used with [OpenBao](./openbao/) to usually mount file secrets, such as json or yaml files.

This is a lot more secure than using ENV, but most containers use ENV config.

## Sources

- **Version:** `v1.6.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/secrets-store-csi-driver)
- **App Sources:**
    - [github.com/kubernetes-sigs/secrets-store-csi-driver](https://github.com/kubernetes-sigs/secrets-store-csi-driver)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver-crds](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver-crds)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Fcsi-node-driver-registrar](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Fcsi-node-driver-registrar)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Flivenessprobe](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Flivenessprobe)
    - [github.com/kubernetes-sigs/secrets-store-csi-driver/tree/main/charts/secrets-store-csi-driver](https://github.com/kubernetes-sigs/secrets-store-csi-driver/tree/main/charts/secrets-store-csi-driver)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
