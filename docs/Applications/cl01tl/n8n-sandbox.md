---
title: n8n Sandbox
description: >-
    Dedicated execution environment for n8n AI Assistant code runner workloads in an isolated namespace.
icon: simple/n8n
---

<h1 align="center">n8n Sandbox</h1>

<figure markdown="span">
  ![n8n Sandbox](/images/logos/n8n.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Dedicated execution environment for n8n AI Assistant code runner workloads in an isolated namespace.</figcaption>
</figure>

</br>

## Notes

n8n Sandbox provides a hardened, isolated runtime service allowing n8n's AI Assistant and execution workflows to run arbitrary Python, JavaScript, and custom code securely without exposing the primary application cluster or workloads.

### Key Features

- **Isolated Code Execution:** Executes sandboxed user and AI-generated scripts in containerized Docker-in-Docker environments.
- **Privileged Namespace Boundary:** Runs under a dedicated `n8n-sandbox` namespace with Pod Security Admission configured to `privileged` for Talos Linux compatibility, while keeping the main `n8n` namespace strictly unprivileged.
- **Mutual TLS Communication:** All gRPC and control communication between the sandbox API service and runner instances is secured with mTLS certificates issued via cert-manager.
- **Strict Ingress Network Policies:** Ingress network policies restrict HTTP and gRPC traffic strictly to the `n8n` namespace and Prometheus scraping endpoints.

## Deployed Resources

| Component              | Details                                |
| ---------------------- | -------------------------------------- |
| **Compute (Requests)** | `20m` CPU / `80Mi` Memory              |
| **Storage Requested**  | 20Gi Total &mdash; `20Gi` (ceph-block) |
| **Observability**      | ServiceMonitor                         |

## Schedules & Backups

| Job Type          | Schedule    |
| ----------------- | ----------- |
| N8n-sandbox Tasks | `0 0 * * 0` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.15.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/n8n-sandbox)
- **App Sources:**
    - [github.com/n8n-io/n8n-sandbox-service](https://github.com/n8n-io/n8n-sandbox-service)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-api](https://hub.docker.com/r/n8nio/n8n-sandbox-service-api)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-runner-dind](https://hub.docker.com/r/n8nio/n8n-sandbox-service-runner-dind)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-sandbox](https://hub.docker.com/r/n8nio/n8n-sandbox-service-sandbox)
    - [github.com/n8n-io/n8n-sandbox-service/tree/main/charts/n8n-sandbox-service](https://github.com/n8n-io/n8n-sandbox-service/tree/main/charts/n8n-sandbox-service)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
