---
title: Grafana Operator
description: >-
    Grafana Operator is a Kubernetes operator built to help you manage your Grafana instances and its resources in and outside of Kubernetes.
icon: simple/grafana
---

<h1 align="center">Grafana Operator</h1>

<figure markdown="span">
  ![Grafana Operator](/images/logos/grafana.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A Kubernetes operator built to help you manage your Grafana instances and its resources in and outside of Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/afoyeur2fqqkgc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Grafana Operator automates the operational lifecycle of Grafana instances, dashboards, folders, and datasources declaratively within the cluster via Kubernetes Custom Resource Definitions (CRDs).

### Architecture & Declarative Lifecycle

The deployment is split between the operator controller and the managed Grafana core instance:

- **Operator Controller**: Runs the upstream `grafana-operator` controller reconciling Grafana instances and associated sub-resources across the cluster.
- **Grafana Core Instance (`grafana-main`)**: Configured with 2 replicas in High Availability (HA) mode, running Grafana 13 connected to a dedicated PostgreSQL database and Valkey caching tiers.
- **External Caching & High Availability**:
    - **Session & Remote Cache**: Powered by `valkey-remote-cache` (`redis` protocol) for distributed caching across replicas.
    - **Unified Alerting**: Clustered alert manager state and deduplication powered by `valkey-unified-alerting`.
- **Database Backend**: Backed by a dedicated CloudNativePG PostgreSQL 18 cluster (`grafana-operator-postgresql-18-cluster`) with scheduled Barman backups.

### Dashboard Provisioning & Standardized Folders

- **Folder Hierarchy**: The chart defines standard root folders matching cluster domains (`Overview`, `Hardware`, `Kubernetes`, `Networking`, `Storage`, `Platform`, `Applications`, `IoT`) with role-based permissions (Admin, Editor, Viewer).
- **Unified Home Dashboard**: Sets `spec.preferences.homeDashboardUid: cluster-home` so the `Overview` home dashboard (`Homelab & Cluster Overview`) loads by default with cluster KPIs, host node stats (Talos + external nodes), and a per-namespace resource explorer.
- **CRD Provisioning**: Dashboards across the homelab are declared as `GrafanaDashboard` custom resources provisioned via `common-helpers` (`{{- include "custom.grafanaDashboards" . }}`) using `common-helpers.grafanaDashboard` defaults and optional per-dashboard filename overrides.
- **Datasources**: Ingests metrics and logs from [Prometheus](./kube-prometheus-stack.md), [Thanos](./thanos.md), and [Loki](./loki.md).

### Authentication & Access Control

- **Pocket ID (OIDC SSO)**: Authenticates through [Pocket ID](./pocket-id-operator.md) (`AlexAuth`) using Generic OAuth with PKCE.
- **Role Mapping**: User groups map dynamically to Grafana roles:
    - `platform-admin` &rarr; Admin
    - `admin` &rarr; Editor
    - `user` &rarr; Viewer
- **Client Provisioning**: The `pocket-id-client` subchart declares the client configuration and credential sync from OpenBao secrets.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `131m` CPU / `799Mi` Memory                              |
| **Storage Requested**  | 14Gi Total &mdash; `14Gi` (local-path)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`grafana.alexlebens.dev`) |
| **Database / Cache**   | CloudNativePG (PostgreSQL), Valkey Cache                 |
| **Authentication**     | Pocket ID (OIDC SSO)                                     |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard        |

## Schedules & Backups

| Job Type         | Schedule       |
| ---------------- | -------------- |
| Postgres Backups | `0 25 5 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v5.26.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/grafana-operator)
- **App Sources:**
    - [github.com/grafana/grafana-operator](https://github.com/grafana/grafana-operator)
    - [github.com/grafana/grafana/pkgs/container/grafana%2Fgrafana](https://github.com/grafana/grafana/pkgs/container/grafana%2Fgrafana)
    - [github.com/grafana/mcp-grafana](https://github.com/grafana/mcp-grafana)
    - [github.com/grafana/grafana-operator/tree/master/deploy/helm/grafana-operator](https://github.com/grafana/grafana-operator/tree/master/deploy/helm/grafana-operator)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
