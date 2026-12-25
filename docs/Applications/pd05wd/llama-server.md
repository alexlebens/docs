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

`llama-server` on `pd05wd` provides dedicated, GPU-accelerated LLM inference and embeddings using [llama.cpp](https://github.com/ggml-org/llama.cpp) with CUDA compilation. It offloads all transformer layers for both models to the host NVIDIA GPU (`--n-gpu-layers 99`) and enables Flash Attention for fast token generation and embedding computation.

It integrates with the [AI Gateway](../cl01tl/ai-gateway.md) running in the `cl01tl` Kubernetes cluster over direct LAN / inter-VLAN routing (`pd05wd.alexlebens.dev`), serving text completions on port 8080 and embeddings on port 8081.

## Service Configuration

- **Host**: `pd05wd`
- **Compose Location**: `infrastructure/hosts/pd05wd/llama-server`
- **Container**: `llama-server`
    - **Image**: `ghcr.io/ggml-org/llama.cpp:server-cuda`
    - **Parameters**:
        - `--hf-repo`: `unsloth/gemma-4-12B-it-GGUF`
        - `--hf-file`: `gemma-4-12b-it-UD-Q4_K_XL.gguf`
        - `--alias`: `gemma4:12b,gemma4`
        - `--port`: `8080`
        - `--ctx-size`: `262144` (256K tokens, full native context window enabled via hybrid SWA + q4_0 KV cache)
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
- **Container**: `llama-server-embedding`
    - **Image**: `ghcr.io/ggml-org/llama.cpp:server-cuda`
    - **Parameters**:
        - `--hf-repo`: `ggml-org/embeddinggemma-2-GGUF`
        - `--hf-file`: `embeddinggemma-2-Q8_0.gguf`
        - `--no-mmproj`: enabled (disables unused multimodal projector to save ~530 MiB VRAM)
        - `--alias`: `embeddinggemma-2:latest,embeddinggemma-2`
        - `--port`: `8081`
        - `--embeddings`: enabled
        - `--pooling`: `mean`
        - `--embd-normalize`: `2`
        - `--ctx-size`: `2048` (2K tokens)
        - `--batch-size` / `--ubatch-size`: `2048` / `512`
        - `--threads` / `--threads-batch`: `4` / `4`
        - `--parallel`: `1`
        - `--n-gpu-layers`: `99` (full VRAM layer offloading to RTX 3080 Ti 12GB)
        - `--flash-attn`: enabled (`on`)
        - `--metrics`: enabled
        - `--api-key`: configured via `LLAMA_API_KEY` environment variable
        - `--cors-origins`: restricted to `localhost`
    - **Network**: Host network mode (`network_mode: host` via WSL 2 Mirrored Mode)
    - **GPU Passthrough**: NVIDIA GPU with all capabilities reserved
- **Tailscale Sidecar**: `tailscale-llama-server`
    - **Hostname**: `llama-server-pd05wd`
    - **Configuration**: Exposes unified HTTPS API over tailnet using `serve.json` (`/v1/embeddings` & `/embedding` &rarr; `8081`, `/` &rarr; `8080`)
- **Storage Volumes**:
    - `models`: Persists Hugging Face cache and GGUF weights at `/models/cache`

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `ghcr.io/ggml-org/llama.cpp`
- **Upstream Repository**: [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
