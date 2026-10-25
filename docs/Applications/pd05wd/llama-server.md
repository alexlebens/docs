---
title: llama-server
description: GPU-accelerated llama.cpp inference engine running on pd05wd
icon: material/server-network
---

<h1 align="center">llama-server (pd05wd)</h1>

<figure markdown="span">
  ![llama.cpp](/images/logos/ollama.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>High-performance GPU-accelerated llama.cpp inference server running on pd05wd.</figcaption>
</figure>

</br>

## Notes

`llama-server` on `pd05wd` provides dedicated, GPU-accelerated LLM inference using [llama.cpp](https://github.com/ggml-org/llama.cpp) with CUDA compilation. It offloads all transformer layers to the host NVIDIA GPU (`--n-gpu-layers 99`) and enables Flash Attention for fast token generation.

It integrates with the [AI Gateway](../cl01tl/ai-gateway.md) running in the `cl01tl` Kubernetes cluster over Tailscale (`llama-server-pd05wd`).

## Service Configuration

- **Host**: `pd05wd`
- **Compose Location**: `infrastructure/hosts/pd05wd/llama-server`
- **Container**: `llama-server`
    - **Image**: `ghcr.io/ggml-org/llama.cpp:server-cuda`
    - **Parameters**:
        - `--hf-repo`: `unsloth/gemma-4-12B-it-GGUF`
        - `--hf-file`: `gemma-4-12b-it-UD-Q4_K_XL.gguf`
        - `--alias`: `gemma4:12b`, `gemma4`
        - `--ctx-size`: `40960` (40K tokens)
        - `--cache-type-k` / `--cache-type-v`: `q4_0`
        - `--threads`: `6` (tuned for AMD Ryzen 7 7800X3D 3D V-Cache cores)
        - `--parallel`: `1`
        - `--n-gpu-layers`: `99` (full VRAM layer offloading to RTX 3080 Ti 12GB)
        - `--flash-attn`: enabled (`on`)
        - `--cont-batching`: enabled
        - `--temp` / `--top-p` / `--top-k` / `--repeat-penalty`: `1.0` / `0.95` / `64` / `1.0` (Gemma 4 sampling defaults)
        - `--jinja`: enabled
        - `--metrics`: enabled (scraped by in-cluster Prometheus over Tailscale HTTPS)
        - `--api-key`: configured via `LLAMA_API_KEY` environment variable
        - `--cors-origins`: restricted to `localhost`
    - **GPU Passthrough**: NVIDIA GPU with all capabilities reserved
- **Tailscale Sidecar**: `tailscale-llama-server`
    - **Hostname**: `llama-server-pd05wd`
    - **Configuration**: Exposes API over tailnet using `serve.json`
- **Storage Volumes**:
    - `models`: Persists Hugging Face cache and GGUF weights at `/models/cache`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `ghcr.io/ggml-org/llama.cpp`
- **Upstream Repository**: [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
