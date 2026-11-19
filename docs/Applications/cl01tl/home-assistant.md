---
title: Home Assistant
description: >-
    Open source home automation that puts local control and privacy first. Powered by a worldwide community of tinkerers and DIY enthusiasts.
icon: material/home-assistant
---

<h1 align="center">Home Assistant</h1>

<figure markdown="span">
  ![Home Assistant](/images/logos/home-assistant.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Open source home automation that puts local control and privacy first. Powered by a worldwide community of tinkerers and DIY enthusiasts.</figcaption>
</figure>

<div align="center">
  <a href="https://home-assistant.alexlebens.dev" class="md-button md-button--app">Home Assistant</a>
</div>

</br>

## Notes

Home Assistant provides centralized home automation, telemetry collection, and local control for smart home devices, sensors, and appliances across protocols such as Zigbee and Matter.

Currently deployed as an active standby workload with configuration seeded and ready for expanded sensor integration.

### Key Features

- **Local-First Home Automation:** Privacy-centric orchestration of smart devices, state triggers, scenes, and dashboards without cloud dependencies.
- **Voice & LLM Assist:** Integrated with [AI Gateway](./ai-gateway.md) using the Extended OpenAI Conversation integration (`gemma4` on `llama-server`) for natural language commands and entity control.
- **Protocol & Integration Hub:** Prepared for IoT integrations covering Matter, Zigbee, MQTT, and local network device bindings.
- **Persistent State on Ceph:** Application configuration, custom components, and SQLite event history persisted on a 5Gi Ceph block PVC (`home-assistant-config`).
- **Data Protection:** Multi-tier scheduled backups orchestrated by VolSync replicating configuration snapshots to Tier A (Synology NAS), Tier C (Raspberry Pi), and Tier D (Backblaze B2).
- **Authentication & SSO:** Single sign-on integrated with Pocket ID via OpenID Connect (OIDC) with automated client registration seeding.
- **Observability:** Native Prometheus `/api/prometheus` endpoint scraped via ServiceMonitor with bearer token authentication, coupled with synthetic Blackbox availability probes and the `Home Assistant` Grafana dashboard (`IoT` folder).

## Deployed Resources

| Component              | Details                                                         |
| ---------------------- | --------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `650Mi` Memory                                      |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                            |
| **Connectivity**       | HTTPRoute via traefik-gateway (`home-assistant.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                            |
| **Observability**      | Blackbox Probe, ServiceMonitor                                  |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `40 10 * * 1` |
| VolSync Backups | `40 9 * * 1`  |
| VolSync Backups | `45 8 * * *`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2026.11.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/home-assistant)
- **App Sources:**
    - [github.com/home-assistant/core](https://github.com/home-assistant/core)
    - [github.com/hazymorning/origami](https://github.com/hazymorning/origami)
    - [github.com/Clooos/Bubble-Card](https://github.com/Clooos/Bubble-Card)
    - [github.com/jcwillox/lovelace-paper-buttons-row](https://github.com/jcwillox/lovelace-paper-buttons-row)
    - [github.com/home-assistant/core/pkgs/container/home-assistant](https://github.com/home-assistant/core/pkgs/container/home-assistant)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
