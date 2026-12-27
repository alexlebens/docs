---
title: AI Gateway
description: >-
    High-performance AI and LLM gateway powered by Bifrost, providing unified routing, failover, and access governance across cloud and local inference models.
icon: material/router-network
---

<h1 align="center">AI Gateway</h1>

<figure markdown="span">
  ![Bifrost](/images/logos/ollama.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>High-performance AI gateway and LLM proxy powered by Bifrost.</figcaption>
</figure>

<div align="center">
  <a href="https://ai-gateway.alexlebens.dev" class="md-button md-button--app">Ai Gateway</a>
</div>

</br>

## Notes

AI Gateway is a centralized, high-throughput LLM gateway deployed in the `ai-gateway` namespace on `cl01tl`. Powered by [Bifrost](https://github.com/maximhq/bifrost) (written in Go), it serves as a lightweight alternative to Python-based proxies with sub-millisecond overhead.

The gateway manages traffic between external frontier models (Google Gemini) and self-hosted inference nodes (`pd05wd` desktop GPU and in-cluster fallback).

### Key Features

- **Granular Access Governance:** Uses Bifrost Virtual Keys to enforce model and provider restrictions per client:
    - **LibreChat Virtual Key (`vk-librechat`):** Governs LibreChat conversational access, enabling Google Gemini frontier models (`gemini-3.5-flash-lite`, `gemini-3.8-flash`) and local llama-server inference models (`gemma4:e4b`, `gemma4:12b`, `qwen3:14b`).
    - **Homelab Virtual Key (`vk-homelab`):** Restricted exclusively to local llama-server inference (`gemma4:e4b`, `gemma4:12b`, `qwen3:14b`, `embeddinggemma:latest`, `embeddinggemma-2:latest`, and OpenAI embedding aliases) for automated services like Paperless-ngx, Frigate, and n8n, preventing unexpected cloud API quota consumption.
- **GitOps Declarative Configuration:** Ingests routes, provider keys, and governance rules from `config.json` via ConfigMap while persisting SQLite state (`config.db` and `logs.db`) on a `ceph-block` PVC backed up by VolSync.
- **Observability:** Prometheus metrics scraping via ServiceMonitor on `/metrics`, consolidated Grafana Dashboard (`AI Processing & Inference`), and synthetic Blackbox probing monitoring `/health` on port 8080.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `100Mi` Memory                                  |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                        |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ai-gateway.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 10 * * 1` |
| VolSync Backups | `30 9 * * 1`  |
| VolSync Backups | `35 7 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.9.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/ai-gateway)
- **App Sources:**
    - [github.com/maximhq/bifrost](https://github.com/maximhq/bifrost)
    - [hub.docker.com/r/maximhq/bifrost](https://hub.docker.com/r/maximhq/bifrost)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
