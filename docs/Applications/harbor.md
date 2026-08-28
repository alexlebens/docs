---
title: Harbor
description: >-
    Harbor is an open source trusted cloud native registry project that stores, signs, and scans content.
icon: simple/harbor
---

<h1 align="center">Harbor</h1>

<figure markdown="span">
  ![Harbor](../images/logos/harbor.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source trusted cloud native registry project that stores, signs, and scans content.</figcaption>
</figure>

<div align="center">
<<<<<<< HEAD
  <a href="https://grafana.alexlebens.dev/goto/bfoydl7ssm22of?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://harbor.alexlebens.dev" class="md-button md-button--app">Harbor</a>
  <a href="https://harbor.alexlebens.dev" class="md-button md-button--app">Harbor</a>
=======
  <a href="https://grafana.alexlebens.dev/goto/bfoydl7ssm22of?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://harbor.alexlebens.dev" class="md-button md-button--app">Harbor</a>
>>>>>>> d4a613d (feat: change links)
</div>

</br>

## Notes

Pull through cache and registry for personal images built in Gitea.

[Talos](./talos) is configured to direct pulls to Docker, GitHub, and others to Harbor first. Stores these images as a cache to avoid rate limiting, primarily by Docker hub.

Any of my own images also get stored here to deploy.

## Sources

- **Version:** `v2.15.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/harbor)
- **App Sources:**
    - [github.com/goharbor](https://github.com/goharbor)
    - [github.com/orgs/goharbor/packages](https://github.com/orgs/goharbor/packages)
    - [github.com/goharbor/harbor-helm](https://github.com/goharbor/harbor-helm)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
