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

Operator to deploy and manage Elasticsearch instances.

Easier to manage then just deploying Helm Charts. Mostly used for [TubeArchivist](./tubearchivist/).

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `5m` CPU / `50Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v3.5.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/elastic-operator)
- **App Sources:**
    - [github.com/elastic/cloud-on-k8s](https://github.com/elastic/cloud-on-k8s)
    - [github.com/elastic/cloud-on-k8s/tree/main/deploy/eck-operator](https://github.com/elastic/cloud-on-k8s/tree/main/deploy/eck-operator)
