---
title: Ollama
description: >-
    Get up and running with Kimi-K2.5, GLM-5, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models.
icon: simple/ollama
---

<h1 align="center">Ollama</h1>

<figure markdown="span">
  ![Ollama](/images/logos/ollama.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Local AI servers.</figcaption>
</figure>

<div align="center">
  <a href="https://ollama.alexlebens.dev" class="md-button md-button--app">Ollama</a>
</div>

</br>

## Notes

[Open WebUI](https://github.com/open-webui/open-webui) front end.

Configured mostly to run the Gemma models, latest being gemma4:e4b.

Tailscale connection to the desktop GPU for larger model processing.

Has a LiteLLM routing proxy to prioritize the desktop GPU, or fallback to local Ollama servers.

## Deployed Resources

| Component              | Details                                                 |
| ---------------------- | ------------------------------------------------------- |
| **Compute (Requests)** | `721m` CPU / `3.1Gi` Memory                             |
| **Storage Requested**  | 41Gi Total &mdash; `41Gi` (ceph-block)                  |
| **Connectivity**       | HTTPRoute via traefik-gateway (`ollama.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                |
| **Observability**      | Blackbox Probe, ServiceMonitor                          |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 20 6 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.40.10`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/ollama)
- **App Sources:**
    - [github.com/ollama/ollama](https://github.com/ollama/ollama)
    - [hub.docker.com/r/ollama/ollama](https://hub.docker.com/r/ollama/ollama)
    - [github.com/BerriAI/litellm](https://github.com/BerriAI/litellm)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
