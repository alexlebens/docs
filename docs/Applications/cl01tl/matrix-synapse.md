---
title: Matrix Synapse
description: >-
    Matrix is the open standard for secure and interoperable real-time communications. Synapse is an open source Matrix homeserver implementation, written and maintained by Element.
icon: simple/matrix
---

<h1 align="center">Matrix Synapse</h1>

<figure markdown="span">
  ![Matrix Synapse](/images/logos/synapse.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Matrix Synapse](/images/logos/synapse-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>The open standard for secure and interoperable real-time communications. Synapse is an open source Matrix homeserver implementation, written and maintained by Element.</figcaption>
</figure>

<div align="center">
  <a href="https://matrix.alexlebens.dev/_matrix/client/versions" class="md-button md-button--app">Matrix</a>
</div>

</br>

## Notes

Matrix Synapse provides a federated, decentralized real-time communication server for the homelab. It serves as the primary backbone for secure chat, appservice bridging, and event webhooks across infrastructure services.

### Key Features

- **Federated Messaging:** Full support for decentralized, end-to-end encrypted messaging via the Matrix protocol.
- **Discord & WhatsApp Bridging:** Integrated `mautrix-discord` and `mautrix-whatsapp` appservice bridges allowing bidirectional chat relay between platforms.
- **Hookshot Integrations:** Matrix Hookshot integration for inbound webhook processing, bot commands, and notification ingestion.
- **High-Performance Caching:** Valkey instances dedicated to Synapse and Hookshot event caching and workers.
- **Clustered Database:** CloudNativePG PostgreSQL 18 HA cluster backend with continuous archiving and scheduled backups.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) via native OIDC.
- **Observability:** Exposes Prometheus metrics for Synapse and Hookshot via dedicated ServiceMonitors, paired with synthetic Blackbox availability probes and the `Matrix Synapse & Hookshot` Grafana dashboard (`applications` folder).

## Deployed Resources

| Component              | Details                                                                                                    |
| ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `98m` CPU / `679Mi` Memory                                                                                 |
| **Storage Requested**  | 25.5Gi Total &mdash; `11.5Gi` (ceph-block), `14Gi` (local-path)                                            |
| **Connectivity**       | HTTPRoute via traefik-gateway (`alexlebens.dev, matrix.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                                                                   |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                                             |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 55 5 * * *` |
| VolSync Backups  | `25 9 * * *`   |
| VolSync Backups  | `30 9 * * *`   |
| VolSync Backups  | `35 9 * * *`   |
| VolSync Backups  | `40 9 * * *`   |
| VolSync Backups  | `45 10 * * 2`  |
| VolSync Backups  | `45 10 * * 3`  |
| VolSync Backups  | `45 10 * * 4`  |
| VolSync Backups  | `45 10 * * 5`  |
| VolSync Backups  | `45 9 * * 2`   |
| VolSync Backups  | `45 9 * * 3`   |
| VolSync Backups  | `45 9 * * 4`   |
| VolSync Backups  | `45 9 * * 5`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.165.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/matrix-synapse)
- **App Sources:**
    - [github.com/element-hq/synapse](https://github.com/element-hq/synapse)
    - [github.com/matrix-org/matrix-hookshot](https://github.com/matrix-org/matrix-hookshot)
    - [github.com/mautrix/discord](https://github.com/mautrix/discord)
    - [github.com/mautrix/whatsapp](https://github.com/mautrix/whatsapp)
    - [github.com/rtsp/docker-lighttpd/pkgs/container/docker-lighttpd](https://github.com/rtsp/docker-lighttpd/pkgs/container/docker-lighttpd)
    - [hub.docker.com/_/alpine](https://hub.docker.com/_/alpine)
    - [github.com/matrix-org/matrix-hookshot/pkgs/container/matrix-hookshot](https://github.com/matrix-org/matrix-hookshot/pkgs/container/matrix-hookshot)
    - [mau.dev/mautrix/discord/container_registry](https://mau.dev/mautrix/discord/container_registry)
    - [mau.dev/mautrix/whatsapp/container_registry](https://mau.dev/mautrix/whatsapp/container_registry)
    - [gitlab.com/ananace/charts/-/tree/master/charts/matrix-synapse](https://gitlab.com/ananace/charts/-/tree/master/charts/matrix-synapse)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
