---
title: pd05wd
description: Windows workstation with dedicated GPU compute for local AI
icon: material/microsoft-windows
---

# pd05wd

## Overview

`pd05wd` is a high-performance Windows workstation with dedicated NVIDIA GPU compute passthrough. It hosts local AI synthesis and inference services accessible across the homelab network via Tailscale sidecars.

## Applications

<div class="grid cards" markdown>

- :material-image-multiple:{ .lg .middle } **[Stable Diffusion WebUI Forge](forge.md)**

    ***

    Optimized Stable Diffusion inference platform leveraging full GPU passthrough for fast image generation and batch rendering.

    [:octicons-arrow-right-24: View Forge Documentation](forge.md)

- :simple-ollama:{ .lg .middle } **[Ollama](ollama.md)**

    ***

    Local large language model (LLM) inference engine serving models directly to homelab tools and agents.

    [:octicons-arrow-right-24: View Ollama Documentation](ollama.md)

- :material-server-network:{ .lg .middle } **[llama-server](llama-server.md)**

    ***

    GPU-accelerated llama.cpp inference engine offloading models directly to NVIDIA VRAM with Flash Attention.

    [:octicons-arrow-right-24: View llama-server Documentation](llama-server.md)

- :material-server-network:{ .lg .middle } **[Komodo Periphery](komodo-periphery.md)**

    ***

    Edge agent managing Docker Compose stacks, container lifecycles, and deployments on pd05wd.

    [:octicons-arrow-right-24: View Komodo Periphery Documentation](komodo-periphery.md)

</div>
