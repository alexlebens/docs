---
title: Searxng
description: >-
    SearXNG is a free internet metasearch engine which aggregates results from various search services and databases.
icon: simple/searxng
---

<h1 align="center">Searxng</h1>

<figure markdown="span">
  ![Searxng](/images/logos/searxng.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A free internet metasearch engine which aggregates results from various search services and databases.</figcaption>
</figure>

<div align="center">
  <a href="https://searxng.alexlebens.dev" class="md-button md-button--app">Searxng</a>
</div>

</br>

## Notes

SearXNG is a privacy-respecting metasearch engine that aggregates search results from over 70 search services without profiling users. Within the homelab ecosystem, it operates as the default browser search provider and powers autonomous web search pipelines for local AI models.

The deployment consists of two distinct controllers:

- **`browser` Controller:** User-facing Web UI running behind an OAuth2-Proxy sidecar for Pocket ID authentication, bundled with an internal Valkey cache instance and a debug utility container.
- **`api` Controller:** Dedicated search API endpoint without SSO middleware, designed specifically for low-latency programmatic web retrieval by [AI Gateway](./ai-gateway.md).

### Key Features

- **Decentralized Metasearch:** Queries multiple upstream search providers simultaneously while stripping tracking parameters and client IP addresses.
- **Dual Controller Architecture:** Separates interactive authenticated browser traffic from automated in-cluster API traffic for LLM Retrieval-Augmented Generation (RAG).
- **In-Memory Caching:** High-speed query caching backed by an embedded Valkey key-value cache.
- **Authentication & SSO:** Browser interface protected behind Pocket ID (OIDC SSO) via OAuth2-Proxy sidecar.
- **Tiered Backups:** Application configurations and browser search history backed up via VolSync across local NAS (Tier A), off-site Pi (Tier C), and cloud object storage (Tier D).
- **Observability:** Prometheus metrics scraped via basic-auth protected endpoints and OAuth2-Proxy metrics, verified by Blackbox uptime probes.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `26m` CPU / `310Mi` Memory                               |
| **Storage Requested**  | 15Gi Total &mdash; `15Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`searxng.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `45 11 * * *` |
| VolSync Backups | `5 10 * * 2`  |
| VolSync Backups | `5 11 * * 2`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `latest`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/searxng)
- **App Sources:**
    - [github.com/searxng/searxng](https://github.com/searxng/searxng)
    - [hub.docker.com/r/searxng/searxng](https://hub.docker.com/r/searxng/searxng)
    - [hub.docker.com/r/valkey/valkey](https://hub.docker.com/r/valkey/valkey)
    - [hub.docker.com/r/ubuntu](https://hub.docker.com/r/ubuntu)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
