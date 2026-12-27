---
title: Stable Diffusion WebUI Forge
description: Optimized Stable Diffusion inference WebUI on pd05wd
icon: material/image-multiple
---

<h1 align="center">Stable Diffusion WebUI Forge</h1>

<figure markdown="span">
  ![Stable Diffusion WebUI Forge](/images/logos/stable-diffusion-forge.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Stable Diffusion WebUI Forge](/images/logos/stable-diffusion-forge-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Stable Diffusion WebUI Forge deployment on pd05wd.</figcaption>
</figure>

</br>

## Notes

Stable Diffusion WebUI Forge is a platform based on Stable Diffusion WebUI to make development easier, optimize resource management, speed up inference, and study experimental features.

Deployed on host `pd05wd` leveraging dedicated NVIDIA GPU compute for accelerated local image synthesis. Accessible across the tailnet via a dedicated Tailscale sidecar container.

## Service Configuration

- **Host**: `pd05wd`
- **Compose Location**: `infrastructure/hosts/pd05wd/forge`
- **Container**: `forge`
    - **Image**: `oromis995/sd-forge-neo:latest`
    - **GPU Passthrough**: NVIDIA GPU with all capabilities and full device access
    - **Command Flags**: `--api --listen --cuda-malloc --xformers --skip-torch-cuda-test --enable-insecure-extension-access`
- **Tailscale Sidecar**: `tailscale-forge`
    - **Hostname**: `forge-pd05wd`
    - **Configuration**: Serves WebUI locally to tailnet members via `serve.json`
- **Storage Volumes**:
    - `./models`: Checkpoint models, LoRAs, and VAEs
    - `./outputs`: Rendered images and batches
    - `./extensions`: Custom WebUI extensions

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Image**: `oromis995/sd-forge-neo`
- **Upstream Repository**: [lllyasviel/stable-diffusion-webui-forge](https://github.com/lllyasviel/stable-diffusion-webui-forge)
