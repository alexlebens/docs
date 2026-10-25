---
title: LibreChat
description: >-
    Every model, one interface. LibreChat seamlessly connects OpenAI, Anthropic, Gemini, Ollama, and local models with full multimodal, code execution, and agent support.
icon: material/application
---

<h1 align="center">LibreChat</h1>

<figure markdown="span">
  ![LibreChat](/images/logos/librechat.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![LibreChat](/images/logos/librechat-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Every model, one interface. LibreChat seamlessly connects OpenAI, Anthropic, Gemini, Ollama, and local models with full multimodal, code execution, and agent support.</figcaption>
</figure>

<div align="center">
  <a href="https://ai.alexlebens.dev" class="md-button md-button--app">Ai</a>
</div>

</br>

## Notes

LibreChat provides a unified open-source conversational AI interface for interacting with diverse LLMs and multimodal models, combining remote API providers with private self-hosted inference into a single chat experience.

In the cluster, LibreChat is deployed with LiteLLM for routing external frontier models (e.g. Google Gemini), LibreChat RAG API with pgvector for context retrieval, Percona MongoDB for primary application state, Valkey for session and conversation caching, MeiliSearch for full-text search, and Garage S3 for multimodal media and asset persistence.

### Key Features

- **Multi-Model Orchestration:** Consolidates Google Gemini frontier models (`gemini-3.5-flash-lite`, `gemini-3.8-flash`) and local inference models (`gemma4:e4b`, `gemma4:12b`, `qwen3:14b`) through [AI Gateway](./ai-gateway.md) with automated fallback to in-cluster CPU inference, preserving in-cluster LiteLLM during gateway evaluation.
- **Multimodal Generation & Web Search:** Generates imagery via Stable Diffusion WebUI Forge on `pd05wd` and executes search grounding via in-cluster [SearXNG](./searxng.md) paired with Tavily extraction.
- **Full-Text & Vector Search:** Fast message and conversation search powered by Meilisearch, paired with document RAG powered by PostgreSQL pgvector (`n8n-postgres-pgvector-cluster`).
- **Authentication:** Native OIDC integration with Pocket ID (`AlexAuth`) using PKCE and automatic login redirection.
- **Object Storage & Asset Retention:** Multi-tier S3 asset bucket (`librechat-assets`) on Garage S3 with automated daily and weekly replication schedules.
- **Observability:** Synthetic internal and external Blackbox probes on `/health`, MeiliSearch and Valkey ServiceMonitors, and MongoDB cluster metrics scraping.

### Model Context Protocol (MCP) Servers

- **Actual Budget:** Stdio execution via `actual-budget-mcp` (`http://actual.actual:80`) using budget ID and session token from OpenBao at `/cl01tl/actual/config`.
- **ArgoCD:** Connected via Streamable HTTP (`http://argocd-mcp.argocd:3000/mcp`) using an MCP token stored in OpenBao at `/cl01tl/argocd/credentials/mcp` (property: `mcp-token`).
- **Calendar:** Connected via Streamable HTTP (`https://calendarmcp.googleapis.com/mcp/v1`) with Google Workspace OAuth.
- **Dawarich:** Connected via Streamable HTTP (`http://dawarich.dawarich:80/api/v1/mcp`) using an API key stored in OpenBao at `/cl01tl/dawarich/key` (property: `key`).
- **Drive:** Connected via Streamable HTTP (`https://drivemcp.googleapis.com/mcp/v1`) with Google Workspace OAuth.
- **Frigate:** Stdio execution via `frigate-mcp` ([jakekeeys/frigate-mcp](https://github.com/jakekeeys/frigate-mcp)) connected to Frigate NVR (`http://frigate.frigate:80`).
- **Gitea:** Connected via Streamable HTTP (`http://gitea-mcp.gitea:8080/mcp`) using a personal access token stored in OpenBao at `/cl01tl/gitea/users/alexlebens` (property: `librechat-cl01tl`).
- **Gmail:** Connected via Streamable HTTP (`https://gmailmcp.googleapis.com/mcp/v1`) with Google Workspace OAuth.
- **Home Assistant:** Connected via Streamable HTTP (`http://home-assistant.home-assistant:80/api/mcp`) using a bearer token stored in OpenBao at `/cl01tl/home-assistant/key` (property: `librechat-cl01tl`).
- **Kaneo:** Connected via Streamable HTTP with OAuth (`https://kaneo.alexlebens.dev/api/mcp`).
- **Karakeep:** Stdio execution via `@karakeep/mcp` connected to Karakeep (`http://karakeep.karakeep.svc.cluster.local:3000`) using an API key from OpenBao at `/cl01tl/karakeep/librechat` (property: `api-key`).
- **Komodo:** Stdio execution via `@samik081/mcp-komodo` connected to Komodo Core (`http://komodo-main.komodo:80`) using an API key and secret from OpenBao at `/cl01tl/komodo/librechat`.
- **n8n Documents:** Connected via SSE (`http://n8n-main.n8n.svc.cluster.local:5678/mcp/documents/sse`) for querying PostgreSQL pgvector document embeddings (Paperless-ngx & documentation).
- **Outline:** Connected via Streamable HTTP (`https://outline.alexlebens.dev/mcp`) using an API key stored in OpenBao at `/cl01tl/outline/api-key` (property: `librechat`).
- **Reactive Resume:** Connected via Streamable HTTP (`https://resume.alexlebens.dev/mcp`) using an API key stored in OpenBao at `/cl01tl/reactive-resume/api-key` (property: `librechat-mcp`).
- **SparkyFitness:** Connected via Streamable HTTP (`http://sparkyfitness-server.sparkyfitness.svc.cluster.local:3010/mcp`) using an API key stored in OpenBao at `/cl01tl/sparkyfitness/api` (property: `librechat`).
- **Trek:** Connected via Streamable HTTP with OAuth (`https://trek.alexlebens.dev/mcp`).

## Deployed Resources

| Component              | Details                                             |
| ---------------------- | --------------------------------------------------- |
| **Compute (Requests)** | `142m` CPU / `749Mi` Memory                         |
| **Storage Requested**  | 11Gi Total &mdash; `11Gi` (ceph-block)              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ai.alexlebens.dev`) |
| **Database / Cache**   | Valkey Cache                                        |
| **Authentication**     | Pocket ID (OIDC SSO)                                |
| **Observability**      | ServiceMonitor                                      |

## Schedules & Backups

| Job Type                  | Schedule     |
| ------------------------- | ------------ |
| S3 Backups (Raspberry Pi) | `30 2 * * 6` |
| S3 Backups (Synology NAS) | `25 3 * * *` |
| S3 Bucket Backups         | `0 0 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.8.7`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/librechat)
- **App Sources:**
    - [github.com/danny-avila/LibreChat](https://github.com/danny-avila/LibreChat)
    - [github.com/BerriAI/litellm](https://github.com/BerriAI/litellm)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch](https://github.com/meilisearch/meilisearch-kubernetes/tree/main/charts/meilisearch)
    - [github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db](https://github.com/percona/percona-helm-charts/tree/main/charts/psmdb-db)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/s3-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
