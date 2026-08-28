---
title: Loki
description: >-
    Loki is a horizontally-scalable, highly-available, multi-tenant log aggregation system inspired by Prometheus.
icon: material/text-box
---

<h1 align="center">Loki</h1>

<figure markdown="span">
  ![Loki](../images/logos/loki.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A horizontally-scalable, highly-available, multi-tenant log aggregation system inspired by Prometheus.</figcaption>
</figure>

<div align="center">
<<<<<<< HEAD
  <a href="https://grafana.alexlebens.dev/goto/ffoyeak26mnswa?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
=======
  <a href="https://grafana.alexlebens.dev/goto/ffoyeak26mnswa?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
>>>>>>> d4a613d (feat: change links)
  <a href="https://loki.alexlebens.dev" class="md-button md-button--app">Loki</a>
</div>

</br>

## Notes

Collects logs from pods and makes them available in Grafana. Uses iSCSI for log storage.

Generally unused as I inspect most logs in [ArgoCD](./argocd/) or [Headlamp](./headlamp/). But this does keep them for longer retention

Maybe someday will integrate AI from [Ollama](./ollama/) to monitor and report on logs.

## Sources

- **Version:** `3.7.7`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/loki)
- **App Sources:**
    - [github.com/grafana/loki](https://github.com/grafana/loki)
    - [github.com/grafana/alloy](https://github.com/grafana/alloy)
    - [github.com/grafana-community/helm-charts/tree/main/charts/loki](https://github.com/grafana-community/helm-charts/tree/main/charts/loki)
    - [github.com/grafana/alloy/tree/main/operations/helm/charts/alloy](https://github.com/grafana/alloy/tree/main/operations/helm/charts/alloy)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
