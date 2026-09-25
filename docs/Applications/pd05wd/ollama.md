---
title: Ollama
description: Local GPU-accelerated large language model runner on pd05wd
icon: simple/ollama
---

<h1 align="center">Ollama</h1>

<figure markdown="span">
  ![Ollama](/images/logos/ollama.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Ollama LLM inference engine running on pd05wd.</figcaption>
</figure>

</br>

## Notes

Ollama enables running large language models locally. On `pd05wd`, it takes advantage of NVIDIA GPU acceleration to run models with optimized quantization and extended context lengths.

Integrates with [LibreChat](../cl01tl/librechat.md) running in the cluster as an upstream AI model backend over Tailscale.

## Service Configuration

- **Host**: `pd05wd`
- **Compose Location**: `infrastructure/hosts/pd05wd/ollama`
- **Container**: `ollama`
    - **Image**: `ollama/ollama:0.34.4`
    - **Environment**:
        - `OLLAMA_KEEP_ALIVE=24h`
        - `OLLAMA_NUM_PARALLEL=1`
        - `OLLAMA_FLASH_ATTENTION=1`
        - `OLLAMA_KV_CACHE_TYPE=q4_0`
        - `OLLAMA_CONTEXT_LENGTH=65536`
    - **GPU Passthrough**: NVIDIA GPU with all capabilities reserved
- **Tailscale Sidecar**: `tailscale-ollama`
    - **Hostname**: `ollama-pd05wd`
    - **Configuration**: Exposes API over tailnet using `serve.json`
- **Storage Volumes**:
    - `ollama`: Persists downloaded models and weights at `/root/.ollama`

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 20 6 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ollama/ollama`
- **Upstream Repository**: [ollama/ollama](https://github.com/ollama/ollama)
