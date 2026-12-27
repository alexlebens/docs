---
title: Elastic Cloud
description: >-
    Elastic Cloud on Kubernetes automates the deployment, provisioning, management, and orchestration of Elasticsearch, Kibana, APM Server, Enterprise Search, Beats, Elastic Agent, Elastic Maps Server, Logstash, Elastic AutoOps Agent, and Elastic Package Registry on Kubernetes based on the operator pattern.
icon: simple/elasticsearch
---

<h1 align="center">Elastic Cloud</h1>

<figure markdown="span">
  ![Elastic Cloud](/images/logos/elasticsearch.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Automates the deployment, provisioning, management, and orchestration of Elasticsearch, Kibana, APM Server, Enterprise Search, Beats, Elastic Agent, Elastic Maps Server, Logstash, Elastic AutoOps Agent, and Elastic Package Registry on Kubernetes based on the operator pattern.</figcaption>
</figure>

</br>

## Notes

Elastic Cloud on Kubernetes (ECK) automates the deployment, lifecycle management, and operational orchestration of Elasticsearch clusters and Elastic stack components on Kubernetes.

### Key Features

- **Target Workloads:** Primarily provisions and manages the dedicated Elasticsearch index cluster supporting [TubeArchivist](./tubearchivist/) for fast video search, indexing, and transcript retrieval.
- **Scoped Management:** Configured with `managedNamespaces: [tubearchivist]` to restrict operator watch scope and enforce least-privilege isolation.
- **Automated Lifecycle & Upgrades:** Handles automated rolling restarts, cluster scaling, and TLS certificate generation/rotation natively via Kubernetes Custom Resource Definitions (CRDs).
- **Telemetry & Metrics:** Telemetry is disabled (`telemetry.disabled: true`) and operator Prometheus metrics are exposed on port `9000`.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `5m` CPU / `40Mi` Memory |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v3.6.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/elastic-operator)
- **App Sources:**
    - [github.com/elastic/cloud-on-k8s](https://github.com/elastic/cloud-on-k8s)
    - [github.com/elastic/cloud-on-k8s/tree/main/deploy/eck-operator](https://github.com/elastic/cloud-on-k8s/tree/main/deploy/eck-operator)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
