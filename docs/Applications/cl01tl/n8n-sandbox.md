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

Provides an isolated environment for the n8n AI Assistant to execute Python, JavaScript, and custom workflow code.

Deployed using the official `n8n-sandbox-service` Helm chart via an umbrella chart with in-cluster Docker-in-Docker runner.

Because the cluster runs on **Talos Linux**, the runner operates with `runner.isolation: privileged` within a dedicated namespace (`n8n-sandbox`) enforced at the Pod Security Admission `privileged` level, keeping the main `n8n` namespace unprivileged and restricted.

Internal communication between the sandbox API and runner is secured via mutual TLS (mTLS) using a local cert-manager self-signed Issuer. Ingress network policies restrict HTTP API access strictly to the `n8n` application and Prometheus scraping.

## Deployed Resources

| Component              | Details                                |
| ---------------------- | -------------------------------------- |
| **Compute (Requests)** | `70m` CPU / `640Mi` Memory             |
| **Storage Requested**  | 20Gi Total &mdash; `20Gi` (ceph-block) |
| **Observability**      | ServiceMonitor                         |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.8.1`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/n8n-sandbox)
- **App Sources:**
    - [github.com/n8n-io/n8n-sandbox-service](https://github.com/n8n-io/n8n-sandbox-service)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-api](https://hub.docker.com/r/n8nio/n8n-sandbox-service-api)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-runner-dind](https://hub.docker.com/r/n8nio/n8n-sandbox-service-runner-dind)
    - [hub.docker.com/r/n8nio/n8n-sandbox-service-sandbox](https://hub.docker.com/r/n8nio/n8n-sandbox-service-sandbox)
    - [github.com/n8n-io/n8n-sandbox-service/tree/main/charts/n8n-sandbox-service](https://github.com/n8n-io/n8n-sandbox-service/tree/main/charts/n8n-sandbox-service)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
