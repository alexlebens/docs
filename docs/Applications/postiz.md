---
title: Postiz
description: >-
    Postiz offers everything you need to manage your social media posts, build an audience, capture leads, and grow your business.
icon: simple/postiz
---

<h1 align="center">Postiz</h1>

<figure markdown="span">
  ![Postiz](../images/logos/postiz.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Offers everything you need to manage your social media posts, build an audience, capture leads, and grow your business.</figcaption>
</figure>

<div align="center">
  <a href="https://postiz.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://postiz-spotlight.alexlebens.net" class="md-button md-button--app">Postiz Spotlight</a>
  <a href="https://postiz-temporal.alexlebens.net" class="md-button md-button--app">Postiz Temporal</a>
</div>

</br>

## Notes

So dumb and complex to set up, has hard dependency on [Temporal](https://github.com/temporalio).

Haven't begun to use, but want to connect to automate posting of my blog.

## Sources

- **Version:** `v2.21.10`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/postiz)
- **App Sources:**
    - [github.com/gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)
    - [github.com/getsentry/spotlight](https://github.com/getsentry/spotlight)
    - [github.com/gitroomhq/postiz-app/pkgs/container/postiz-app](https://github.com/gitroomhq/postiz-app/pkgs/container/postiz-app)
    - [github.com/getsentry/spotlight/pkgs/container/spotlight](https://github.com/getsentry/spotlight/pkgs/container/spotlight)
    - [hub.docker.com/r/temporalio/server](https://hub.docker.com/r/temporalio/server)
    - [hub.docker.com/r/temporalio/admin-tools](https://hub.docker.com/r/temporalio/admin-tools)
    - [hub.docker.com/r/temporalio/ui](https://hub.docker.com/r/temporalio/ui)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/temporalio/helm-charts/tree/main/charts/temporal](https://github.com/temporalio/helm-charts/tree/main/charts/temporal)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
