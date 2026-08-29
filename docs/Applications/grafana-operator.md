---
title: Grafana Operator
description: >-
    Grafana Operator is a Kubernetes operator built to help you manage your Grafana instances and its resources in and outside of Kubernetes.
icon: simple/grafana
---

<h1 align="center">Grafana Operator</h1>

<figure markdown="span">
  ![Grafana Operator](../images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes operator built to help you manage your Grafana instances and its resources in and outside of Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyeur2fqqkgc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Dashboards are provisioned by json in a "dashboards" folder in each chart that is added by a GrafanaDashboard CRD. Datasources are from [Prometheus](./kube-prometheus-stack.md) and [Loki](./loki.md).

## Sources

- **Version:** `v5.25.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grafana-operator)
- **App Sources:**
    - [github.com/grafana/grafana-operator](https://github.com/grafana/grafana-operator)
    - [github.com/grafana/grafana/pkgs/container/grafana%2Fgrafana](https://github.com/grafana/grafana/pkgs/container/grafana%2Fgrafana)
    - [github.com/grafana/grafana-operator/tree/master/deploy/helm/grafana-operator](https://github.com/grafana/grafana-operator/tree/master/deploy/helm/grafana-operator)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
