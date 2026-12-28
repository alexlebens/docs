---
title: LibreChat MCP Servers
description: Deployed Model Context Protocol (MCP) server integrations and OpenBao secret mappings for LibreChat.
icon: material/connection
---

<h1 align="center">LibreChat MCP Servers</h1>

<figure markdown="span">
  ![LibreChat](/images/logos/librechat.webp#only-light){ width="250" loading=lazy .no-image-shadow }
  ![LibreChat](/images/logos/librechat-dark.webp#only-dark){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Deployed Model Context Protocol (MCP) server integrations and transport architecture for LibreChat.</figcaption>
</figure>

</br>

## Overview & Topology

[LibreChat](../../Applications/cl01tl/librechat.md) acts as the central Model Context Protocol (MCP) client/host in `cl01tl`, connecting LLM conversations and Agents to internal Kubernetes services, local `stdio` tool wrappers, and external OAuth-authenticated APIs.

```mermaid
flowchart LR
    LC["LibreChat (librechat-main)"] -->|"streamable-http / sse (allowedAddresses)"| HTTP["In-Cluster & Ingress MCPs<br/>(AFFiNE, ArgoCD, Dawarich, Gitea, Grafana,<br/>Home Assistant, Kaneo, n8n-documents, Outline,<br/>Reactive Resume, Rybbit, SparkyFitness,<br/>Trek, Google Workspace)"]
    LC -->|"stdio (isolated /tmp/* + 300s initTimeout)"| STDIO["Local npx / uvx MCPs<br/>(Actual Budget, *arr Stack, Excalidraw, Frigate,<br/>Garage S3, Harbor, Immich, Jellyfin, Karakeep,<br/>Kiwix, Komodo, Mealie, Memos, n8n, Navidrome,<br/>ntfy, Paperless-ngx, Seerr, Talos, Thanos)"]
    OB["OpenBao (ClusterSecretStore)"] -->|"ExternalSecret: librechat-secrets & librechat-talosconfig"| LC
```

> [!NOTE]
> All `stdio` MCP servers in `librechat.yaml` use isolated cache directories (`/tmp/npx-<server>` for `npm_config_cache`, `/tmp/uv-<server>` and `/tmp/uv-tools-<server>` for `UV_CACHE_DIR` / `UV_TOOL_DIR`) and `initTimeout: 300000` (5 minutes). Sharing `/home/node/.npm/_npx` across concurrent startups causes race-condition `MODULE_NOT_FOUND` corruption, and a short `initTimeout` kills cold `npx` / `uvx` downloads mid-extraction when many servers start in parallel.

---

## Configured MCP Servers

The following **40** MCP servers are configured in `clusters/cl01tl/helm/librechat/config/librechat.yaml`, with credentials synced from OpenBao via `ExternalSecret` (`librechat-secrets` and `librechat-talosconfig`):

| Server            | Transport         | Endpoint / Package                                                            | OpenBao Secret Path & Property                                             |
| :---------------- | :---------------- | :---------------------------------------------------------------------------- | :------------------------------------------------------------------------- |
| `actual-budget`   | `stdio`           | `npx -y actual-budget-mcp` → `http://actual.actual:80`                        | `/cl01tl/actual/config` (`budget-id`, `session-token`)                     |
| `affine`          | `streamable-http` | `http://affine.affine:80/api/workspaces/<workspace-id>/mcp`                   | `/cl01tl/affine/librechat-cl01tl` (`token`, `workspace-id`)                |
| `argocd`          | `streamable-http` | `http://argocd-mcp.argocd:3000/mcp`                                           | `/cl01tl/argocd/credentials/mcp` (`mcp-token`)                             |
| `arr-stack`       | `stdio`           | `npx -y mcp-arr-server` → `sonarr`, `radarr`, `lidarr`, `prowlarr` (`:80`)    | `/cl01tl/{sonarr,radarr,lidarr,prowlarr}/key` (`key`)                      |
| `arr-stack-4k`    | `stdio`           | `npx -y mcp-arr-server` → `sonarr-4k`, `radarr-4k` (`:80`)                    | `/cl01tl/{sonarr-4k,radarr-4k}/key` (`key`)                                |
| `arr-stack-anime` | `stdio`           | `npx -y mcp-arr-server` → `sonarr-anime`, `radarr-anime` (`:80`)              | `/cl01tl/{sonarr-anime,radarr-anime}/key` (`key`)                          |
| `calendar`        | `streamable-http` | `https://calendarmcp.googleapis.com/mcp/v1` (OAuth)                           | `/google/workspace/mcp` (`google-workspace-mcp-client-{id,secret}`)        |
| `dawarich`        | `streamable-http` | `http://dawarich.dawarich:80/api/v1/mcp`                                      | `/cl01tl/dawarich/key` (`api-key`)                                         |
| `drive`           | `streamable-http` | `https://drivemcp.googleapis.com/mcp/v1` (OAuth)                              | `/google/workspace/mcp` (`google-workspace-mcp-client-{id,secret}`)        |
| `excalidraw`      | `stdio`           | `npx -y mcp-excalidraw`                                                       | _None_                                                                     |
| `frigate`         | `stdio`           | `uvx --from .../frigate-mcp` → `http://frigate.frigate:80`                    | _None (unauthenticated internal service)_                                  |
| `garage-a`        | `stdio`           | `npx -y aws-s3-mcp` → `ps02sn` Garage S3 (`ENDPOINT`, `AWS_FORCE_PATH_STYLE`) | `/ps02sn/garage/keys/read` (read-only), `/ps02sn/garage/config`            |
| `garage-b`        | `stdio`           | `npx -y aws-s3-mcp` → `cl01tl` Garage S3 (`ENDPOINT`, `AWS_FORCE_PATH_STYLE`) | `/cl01tl/garage/keys/read` (read-only), `/cl01tl/garage/config`            |
| `gitea`           | `streamable-http` | `http://gitea-mcp.gitea:8080/mcp`                                             | `/cl01tl/gitea/users/alexlebens` (`librechat-cl01tl`)                      |
| `grafana`         | `streamable-http` | `http://grafana-mcp.grafana-operator:8000/mcp` (`grafana/mcp-grafana`)        | `/cl01tl/grafana/config` (`admin-user`, `admin-password` in `grafana-mcp`) |
| `harbor`          | `stdio`           | `npx -y mcp-harbor` → `http://harbor-core.harbor:80`                          | `/cl01tl/harbor/config` (`admin-password`)                                 |
| `gmail`           | `streamable-http` | `https://gmailmcp.googleapis.com/mcp/v1` (OAuth)                              | `/google/workspace/mcp` (`google-workspace-mcp-client-{id,secret}`)        |
| `home-assistant`  | `streamable-http` | `http://home-assistant.home-assistant:80/api/mcp`                             | `/cl01tl/home-assistant/key` (`librechat-cl01tl`)                          |
| `immich`          | `stdio`           | `uvx immich-photo-manager` → `http://immich-main.immich:80/api`               | `/cl01tl/immich/api-key` (`memories`)                                      |
| `jellyfin`        | `stdio`           | `npx -y jellyfin-mcp` → `http://jellyfin.jellyfin:8096`                       | `/cl01tl/jellyfin/metrics` (`token`)                                       |
| `kaneo`           | `streamable-http` | `https://kaneo.alexlebens.dev/api/mcp` (OAuth)                                | _OAuth (Pocket ID / user session)_                                         |
| `karakeep`        | `stdio`           | `npx -y @karakeep/mcp` (hyphen-fix wrapper) → `karakeep.karakeep:3000`        | `/cl01tl/karakeep/librechat` (`api-key`)                                   |
| `kiwix`           | `stdio`           | `uvx kiwix-mcp` → `http://kiwix.kiwix:80`                                     | _None_                                                                     |
| `komodo`          | `stdio`           | `npx -y @samik081/mcp-komodo` → `http://komodo-main.komodo:80`                | `/cl01tl/komodo/librechat` (`key`, `secret`)                               |
| `mealie`          | `stdio`           | `npx -y @ni-c/mealie-mcp` → `http://mealie.mealie:9000`                       | `/cl01tl/mealie/api-key` (`librechat-cl01tl`)                              |
| `memos`           | `stdio`           | `npx -y @chenyqthu/mcp-server-memos` → `http://memos.memos:80`                | `/cl01tl/memos/token` (`librechat-cl01tl`)                                 |
| `n8n`             | `stdio`           | `npx -y n8n-mcp` → `http://n8n-main.n8n.svc.cluster.local:5678`               | `/cl01tl/n8n/key` (`librechat-api`)                                        |
| `n8n-documents`   | `sse`             | `http://n8n-main.n8n.svc.cluster.local:5678/mcp/documents/sse`                | _None (pgvector Paperless/docs RAG workflow)_                              |
| `navidrome`       | `stdio`           | `npx -y navidrome-mcp` → `http://navidrome-main.navidrome:80`                 | `/cl01tl/navidrome/users/admin` (`user`, `password`)                       |
| `ntfy`            | `stdio`           | `npx -y ntfy-mcp-server` → `http://ntfy.ntfy:80`                              | `/cl01tl/ntfy/users/cl01tl` (`token`)                                      |
| `outline`         | `streamable-http` | `https://outline.alexlebens.dev/mcp`                                          | `/cl01tl/outline/api-key` (`librechat`)                                    |
| `paperless`       | `stdio`           | `npx -y @baruchiro/paperless-mcp` → `http://paperless-ngx.paperless-ngx:80`   | `/cl01tl/paperless-ngx/api` (`auth-token`)                                 |
| `radarr-standup`  | `stdio`           | `npx -y mcp-arr-server` → `http://radarr-standup.radarr-standup:80`           | `/cl01tl/radarr-standup/key` (`key`)                                       |
| `reactive-resume` | `streamable-http` | `https://resume.alexlebens.dev/mcp`                                           | `/cl01tl/reactive-resume/api-key` (`librechat-mcp`)                        |
| `rybbit`          | `streamable-http` | `http://rybbit-backend.rybbit:3001/api/mcp`                                   | `/cl01tl/rybbit/key` (`librechat-api`)                                     |
| `seerr`           | `stdio`           | `npx -y @jhomen368/overseerr-mcp` → `http://seerr-seerr-chart.seerr:80`       | `/cl01tl/seerr/api-key` (`api-key`)                                        |
| `sparkyfitness`   | `streamable-http` | `http://sparkyfitness-server.sparkyfitness.svc.cluster.local:3010/mcp`        | `/cl01tl/sparkyfitness/api` (`librechat`)                                  |
| `talos`           | `stdio`           | `npx -y talos-mcp` (`TALOSCONFIG=/home/node/.talos/config`)                   | `/cl01tl/talos/talosconfig` (`read-config`)                                |
| `thanos`          | `stdio`           | `uvx prometheus-mcp-server` → `http://thanos-query-frontend.thanos:9090`      | _None (unauthenticated internal service)_                                  |
| `trek`            | `streamable-http` | `https://trek.alexlebens.dev/mcp` (OAuth)                                     | `/cl01tl/trek/mcp/librechat` (`clientId`, `clientSecret`)                  |
