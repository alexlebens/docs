---
title: n8n
description: >-
    Fair-code workflow automation platform with native AI capabilities to build complex automations.
icon: simple/n8n
---

<h1 align="center">n8n</h1>

<figure markdown="span">
  ![n8n](/images/logos/n8n.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Fair-code workflow automation platform with native AI capabilities to build complex automations.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

n8n is an extensible, fair-code workflow automation tool deployed to orchestrate event-driven automations across the homelab, integrating IoT hardware, notification pipelines, media automation, and paperless document indexing.

### Key Features

- **Queue Mode Architecture:** Decouples the web UI/webhook ingest from execution via dedicated Valkey message brokers and asynchronous worker instances.
- **Persistent Storage & State:** Backed by CloudNative-PG PostgreSQL clusters with pgvector support for AI vector embeddings and state persistence.
- **Integrated AI & Sandboxing:** Leverages local LLMs and embeddings via [AI Gateway](./ai-gateway.md) alongside a dedicated `n8n-sandbox-service` runner for isolated code execution.
- **Authentication:** Protected behind Pocket ID (OIDC SSO) via OAuth2-Proxy with bypass rules for external webhooks and health endpoints.

## Deployed Resources

| Component              | Details                                                        |
| ---------------------- | -------------------------------------------------------------- |
| **Compute (Requests)** | `135m` CPU / `1.5Gi` Memory                                    |
| **Storage Requested**  | 35Gi Total &mdash; `10Gi` (ceph-block), `25Gi` (local-storage) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`n8n.alexlebens.dev`)           |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                       |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                             |
| **Observability**      | Blackbox Probe, ServiceMonitor                                 |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 15 6 * * *` |
| Postgres Backups | `0 20 6 * * *` |
| VolSync Backups  | `0 10 * * *`   |
| VolSync Backups  | `50 10 * * 2`  |
| VolSync Backups  | `50 9 * * 2`   |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.8.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/n8n)
- **App Sources:**
    - [github.com/n8n-io/n8n](https://github.com/n8n-io/n8n)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [hub.docker.com/r/n8nio/n8n](https://hub.docker.com/r/n8nio/n8n)
    - [hub.docker.com/r/n8nio/runners](https://hub.docker.com/r/n8nio/runners)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/n8n-io/n8n-hosting/tree/main/charts/n8n](https://github.com/n8n-io/n8n-hosting/tree/main/charts/n8n)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
