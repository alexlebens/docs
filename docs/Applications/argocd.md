---
title: Argo CD
description: >-
    Argo CD is a declarative, GitOps continuous delivery tool for Kubernetes.
icon: simple/argo
---

<h1 align="center">ArgoCD</h1>

<figure markdown="span">
  ![ArgoCD](../images/logos/argo-cd.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A declarative, GitOps continuous delivery tool for Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoybxdr3asxsc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://argocd.alexlebens.dev" class="md-button md-button--app">Argocd</a>
</div>

</br>

## Notes

Syncs from templates defined in the [infrastructure](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/manifests/) repo, manifests branch. Deeply integrated with Gitea and the rendered manifests system. Enables fully GitOps management of the cluster, any changes to state must be made through this pipeline.

Also used as a dashboard for resources, mostly for logs and restarting deployments. This is also done in [Headlamp](./headlamp/), which is the full-featured dashboard.

## Sources

- **Version:** `v3.5.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/argocd)
- **App Sources:**
    - [github.com/argoproj/argo-cd](https://github.com/argoproj/argo-cd)
    - [github.com/argoproj/argo-helm/tree/main/charts/argo-cd](https://github.com/argoproj/argo-helm/tree/main/charts/argo-cd)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
