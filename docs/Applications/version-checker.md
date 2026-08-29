---
title: Version Checker
description: >-
    Kubernetes utility for exposing image versions in use, compared to latest available upstream, as metrics.
icon: simple/kubernetes
---

<h1 align="center">Version Checker</h1>

<figure markdown="span">
  ![Version Checker](../images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Kubernetes utility for exposing image versions in use, compared to latest available upstream, as metrics.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyfz6xt91c0b?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Used as a backup and validation of Renovate's checks though the dashboard is a little confusing. I'm not sure how useful this is in practice, I may try to explore other options.

## Sources

- **Version:** `v0.11.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/version-checker)
- **App Sources:**
    - [github.com/jetstack/version-checker](https://github.com/jetstack/version-checker)
    - [quay.io/repository/jetstack/version-checker?tab=tags](https://quay.io/repository/jetstack/version-checker?tab=tags)
    - [github.com/jetstack/version-checker/tree/main/deploy/charts/version-checker](https://github.com/jetstack/version-checker/tree/main/deploy/charts/version-checker)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
