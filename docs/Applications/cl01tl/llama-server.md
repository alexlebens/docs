---
title: llama-server
description: >-
    High-performance, minimal LLM inference server powered by llama.cpp serving Gemma 4 chat and EmbeddingGemma models in-cluster.
icon: material/server-network
---

<h1 align="center">llama-server</h1>

<figure markdown="span">
  ![llama.cpp](/images/logos/ollama.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>High-performance local LLM and embedding server powered by llama.cpp.</figcaption>
</figure>

</br>

## Notes

`llama-server` provides lightweight, native C++ inference in the `cl01tl` cluster using [llama.cpp](https://github.com/ggml-org/llama.cpp). It serves as the in-cluster CPU fallback behind the [AI Gateway](./ai-gateway.md).

Unlike multi-tenant model runtimes, `llama-server` runs dedicated, decoupled processes for chat completions and vector embeddings with deterministic resource allocation and native OpenAI API compatibility (`/v1/chat/completions`, `/v1/embeddings`).

### Key Features

- **Dedicated Gemma 4 Chat Server:** Runs `unsloth/gemma-4-E4B-it-GGUF` (Q4_K_M quant, ~8B parameters) on port 8080 with a bounded 4096 context window and 2 CPU threads.
- **Dedicated Embedding Server (v1):** Runs `ggml-org/embeddinggemma-300M-GGUF` (Q8_0 quant, 300M text-only embedding model) on port 8081 for backward-compatibility with existing vector stores.
- **Dedicated Embedding Server (v2):** Runs `ggml-org/embeddinggemma-2-GGUF` (Q8_0 quant, 270M multimodal embedding backbone) on port 8082 for migration to Google's latest embedding generation.
- **Direct Hugging Face Ingestion:** Downloads and verifies GGUF models directly on first boot, caching weights on shared CephFS volumes (`--load-mode none`) to support horizontal multi-replica scaling.
- **Deterministic Resource Footprint:** Eliminates dynamic memory swapping and runtime daemon overhead, operating within strict CPU/memory boundaries.
- **Authentication & CORS Hardening:** Enforces Bearer token authentication via OpenBao (`/cl01tl/llama-server/key`) and restricts CORS origin reflection to `localhost`, permitting strictly authorized server-to-server inference calls from AI Gateway.
- **Observability:** Prometheus metrics scraping via ServiceMonitors on `/metrics` (`llamacpp:requests_deferred`, `requests_processing`, tokens/sec, KV cache saturation), Prometheus alerting rules for queue backups and slow throughput, and synthetic Blackbox probing on `/health`.

## Deployed Resources

| Component              | Details                                                                                                          |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `300m` CPU / `7Gi` Memory                                                                                        |
| **Storage Requested**  | 21Gi Total &mdash; `21Gi` (ceph-filesystem: 15Gi chat, 3Gi embeddings, 3Gi embeddings-2)                         |
| **Connectivity**       | Internal ClusterIP (`llama-server-gemma:8080`, `llama-server-embeddings:8081`, `llama-server-embeddings-2:8082`) |
| **Observability**      | ServiceMonitor, PrometheusRule, Blackbox Probe                                                                   |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `server-b11854`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/llama-server)
- **App Sources:**
    - [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
    - [ghcr.io/ggml-org/llama.cpp](https://ghcr.io/ggml-org/llama.cpp)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
