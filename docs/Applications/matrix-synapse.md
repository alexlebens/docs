---
title: Matrix Synapse
description: >-
    Matrix is the open standard for secure and interoperable real-time communications. Synapse is an open source Matrix homeserver implementation, written and maintained by Element.
icon: simple/matrix
---

<h1 align="center">Matrix Synapse</h1>

<figure markdown="span">
  ![Matrix Synapse](../images/logos/synapse.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Matrix Synapse](../images/logos/synapse-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }    
  <figcaption>The open standard for secure and interoperable real-time communications. Synapse is an open source Matrix homeserver implementation, written and maintained by Element.</figcaption>
</figure>

<div align="center">
  <a href="https://matrix.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
</div>

</br>

## Notes

Very difficult to maintain, especially with encryption. Works as a kind of selfhosted Slack.

Used mostly for bridging Discord and WhatsApp.

## Sources

- **Version:** `vv1.161.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/matrix-synapse)
- **App Sources:**
    - [github.com/element-hq/synapse](https://github.com/element-hq/synapse)
    - [github.com/matrix-org/matrix-hookshot](https://github.com/matrix-org/matrix-hookshot)
    - [github.com/mautrix/discord](https://github.com/mautrix/discord)
    - [github.com/mautrix/whatsapp](https://github.com/mautrix/whatsapp)
    - [github.com/rtsp/docker-lighttpd/pkgs/container/docker-lighttpd](https://github.com/rtsp/docker-lighttpd/pkgs/container/docker-lighttpd)
    - [hub.docker.com/\_/alpine](https://hub.docker.com/_/alpine)
    - [hub.docker.com/r/halfshot/matrix-hookshot](https://hub.docker.com/r/halfshot/matrix-hookshot)
    - [mau.dev/mautrix/discord/container_registry](https://mau.dev/mautrix/discord/container_registry)
    - [mau.dev/mautrix/whatsapp/container_registry](https://mau.dev/mautrix/whatsapp/container_registry)
    - [gitlab.com/ananace/charts/-/tree/master/charts/matrix-synapse](https://gitlab.com/ananace/charts/-/tree/master/charts/matrix-synapse)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
