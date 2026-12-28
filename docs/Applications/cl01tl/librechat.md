---
title: LibreChat
description: >-
    Every model, one interface. LibreChat seamlessly connects OpenAI, Anthropic, Gemini, and local models with full multimodal, code execution, and agent support.
icon: material/application
---

<h1 align="center">LibreChat</h1>

<figure markdown="span">
  ![LibreChat](/images/logos/librechat.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![LibreChat](/images/logos/librechat-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Every model, one interface. LibreChat seamlessly connects OpenAI, Anthropic, Gemini, and local models with full multimodal, code execution, and agent support.</figcaption>
</figure>

<div align="center">
  <a href="https://ai.alexlebens.dev" class="md-button md-button--app">Ai</a>
</div>

</br>

## Notes

LibreChat provides a unified open-source conversational AI interface for interacting with diverse LLMs and multimodal models, combining remote API providers with private self-hosted inference into a single chat experience.

In the cluster, LibreChat routes all model requests through [AI Gateway](./ai-gateway.md), with LibreChat RAG API with pgvector for context retrieval, Percona MongoDB for primary application state, Valkey for session and conversation caching, MeiliSearch for full-text search, and Garage S3 for multimodal media and asset persistence.

### Key Features

- **Multi-Model Orchestration:** Consolidates Google Gemini frontier models (`gemini-3.5-flash-lite`, `gemini-3.8-flash`) and local inference models (`gemma4:e4b`, `gemma4:12b`, `qwen3:14b`) through [AI Gateway](./ai-gateway.md) with automated fallback to in-cluster CPU inference.
- **Multimodal Generation & Web Search:** Generates imagery via Stable Diffusion WebUI Forge on `pd05wd` and executes search grounding via in-cluster [SearXNG](./searxng.md) paired with Tavily extraction.
- **Full-Text & Vector Search:** Fast message and conversation search powered by Meilisearch, paired with document RAG powered by PostgreSQL pgvector (`n8n-postgres-pgvector-cluster`).
- **Authentication:** Native OIDC integration with Pocket ID (`AlexAuth`) using PKCE and automatic login redirection.
- **Object Storage & Asset Retention:** Multi-tier S3 asset bucket (`librechat-assets`) on Garage S3 with automated daily and weekly replication schedules.
- **Observability:** Synthetic internal and external Blackbox probes on `/health`, MeiliSearch and Valkey ServiceMonitors, and MongoDB cluster metrics scraping.

### Model Context Protocol (MCP) Servers

LibreChat connects to **41** configured MCP servers across in-cluster services (`streamable-http` / `sse`), isolated `stdio` wrappers (`npx` / `uvx`), and external OAuth APIs (Google Workspace, Kaneo, Trek), with credentials synced from OpenBao via `librechat-secrets` and `librechat-talosconfig`.

- See [LibreChat MCP Servers](../../Infrastructure/Configuration/mcp-servers.md) for the complete list of deployed servers, OpenBao secret mappings, and `stdio` cache/timeout configuration.

## Deployed Resources

| Component              | Details                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Compute (Requests)** | `542m` CPU / `2.1Gi` Memory                                                          |
| **Storage Requested**  | 21Gi Total &mdash; `10Gi` (ceph-block), `11Gi` (local-storage)                       |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ai.alexlebens.dev, librechat-assets.alexlebens.dev`) |
| **Database / Cache**   | Percona MongoDB, Valkey Cache                                                        |
| **Authentication**     | Pocket ID (OIDC SSO)                                                                 |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                       |

## Schedules & Backups

| Job Type                  | Schedule     |
| ------------------------- | ------------ |
| S3 Backups (Raspberry Pi) | `30 2 * * 6` |
| S3 Backups (Synology NAS) | `25 3 * * *` |
| S3 Bucket Backups         | `0 0 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.8.7`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/librechat)
- **App Sources:**
    - [github.com/danny-avila/LibreChat](https://github.com/danny-avila/LibreChat)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db](https://github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
