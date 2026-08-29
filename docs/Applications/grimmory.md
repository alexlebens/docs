---
title: Grimmory
description: >-
    Grimmory is a self-hosted application for managing your entire book collection in one place.
icon: material/bookshelf
---

<h1 align="center">Grimmory</h1>

<figure markdown="span">
  ![Grimmory](../images/logos/grimmory.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A self-hosted application for managing your entire book collection in one place.</figcaption>
</figure>

<div align="center">
  <a href="https://grimmory.alexlebens.dev" class="md-button md-button--app">Grimmory</a>
</div>

</br>

## Notes

Used to be called 'Booklore'. Very good management for books. Can even email to Kindle.

Only app that uses [MariaDB](./mariadb-operator/).

## Sources

- **Version:** `v3.3.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grimmory)
- **App Sources:**
    - [github.com/grimmory-tools/grimmory](https://github.com/grimmory-tools/grimmory)
    - [github.com/grimmory-tools/grimmory/pkgs/container/grimmory](https://github.com/grimmory-tools/grimmory/pkgs/container/grimmory)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster](https://github.com/mariadb-operator/mariadb-operator/tree/main/deploy/charts/mariadb-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
