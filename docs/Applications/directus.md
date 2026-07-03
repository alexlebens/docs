---
title: Directus
description: >-
    Directus is a real-time API and App dashboard for managing SQL database content.
icon: simple/directus
---

<h1 align="center">Directus</h1>

<figure markdown="span">
  ![Directus](../images/logos/directus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A real-time API and App dashboard for managing SQL database content.</figcaption>
</figure>

<div align="center">
  <a href="https://directus.alexlebens.net" class="md-button md-button--app">Directus</a>
</div>

</br>

## Notes

Content Management System. Used to be used for my blog, but removed after liscense changes. Will remove at a future date.

Most information is stored here and accessed at build time. Webhook setup so when I publish a blog post here it will initiate a new build of the image.

## Sources

- **Version:** `12.1.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/directus)
- **App Sources:**
    - [github.com/directus/directus](https://github.com/directus/directus)
    - [github.com/directus/directus/pkgs/container/directus](https://github.com/directus/directus/pkgs/container/directus)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/rclone-bucket)
