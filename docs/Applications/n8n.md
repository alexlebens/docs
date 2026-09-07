---
title: n8n
description: >-
    Fair-code workflow automation platform with native AI capabilities to build complex automations.
icon: simple/n8n
---

<h1 align="center">n8n</h1>

<figure markdown="span">
  ![n8n](../images/logos/n8n.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Fair-code workflow automation platform with native AI capabilities to build complex automations.</figcaption>
</figure>

<div align="center">
  <a href="https://n8n.alexlebens.dev" class="md-button md-button--app">n8n</a>
</div>

</br>

## Notes

Self-hosted workflow automation platform used for event-based automation, integrating IoT devices, Paperless-ngx, and internal services.

Configured in Queue Mode with a dedicated CloudNative-PG PostgreSQL database and Valkey message broker for distributed worker execution.

Connected to in-cluster Ollama for AI Assistant workflow generation and an isolated `n8n-sandbox-service` for secure sandboxed code execution.

Webhook endpoints are directly accessible for triggers, while the web UI and management API are protected behind Pocket-ID OIDC authentication via OAuth2-Proxy.

## Sources

- **Version:** `1.82.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/n8n)
- **App Sources:**
    - [github.com/n8n-io/n8n](https://github.com/n8n-io/n8n)
    - [hub.docker.com/r/n8nio/n8n](https://hub.docker.com/r/n8nio/n8n)
    - [github.com/n8n-io/n8n-hosting/tree/main/charts/n8n](https://github.com/n8n-io/n8n-hosting/tree/main/charts/n8n)
    - [github.com/n8n-io/n8n-sandbox-service](https://github.com/n8n-io/n8n-sandbox-service)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
