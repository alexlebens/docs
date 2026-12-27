---
title: common-helpers
description: Reusable Helm helper chart providing standardized labels, domain helpers, secret conventions, Blackbox Probes, and GrafanaDashboard provisioning.
icon: material/code-braces
---

<h1 align="center">common-helpers</h1>

<figure markdown="span">
  ![Kubernetes Logo](/images/logos/kubernetes.webp){ width="180" loading=lazy .no-image-shadow }
  <figcaption>Reusable Helm helper chart providing standardized labels, domain helpers, secret naming, Probe resources, and GrafanaDashboard provisioning.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers" class="md-button md-button--primary">Chart Source</a>
  <a href="https://helm.sh/docs/topics/library_charts/" class="md-button">Helm Library Charts</a>
</div>

</br>

## Overview

`common-helpers` is an importable Helm helper chart providing both reusable Go named templates (`_helpers.tpl`, `_grafana-dashboard.tpl`) and optional resource templates (`Probe` and `GrafanaDashboard` manifests) that other charts inherit as a subchart dependency.

The goal of `common-helpers` is to eliminate boilerplate and maintain consistency across all homelab charts for:

1. **Kubernetes Standard Labels:** Enforces uniform instance and part-of labels for ArgoCD and Prometheus selectors.
2. **Domain & Hostname Resolution:** Dynamically constructs FQDNs using centralized domain overrides (both public `.alexlebens.dev` and private Tailscale `.boreal-beaufort.ts.net`).
3. **Secret Naming Conventions:** Standardizes secret names for OpenID Connect (OIDC) and OAuth2-Proxy credentials across microservices.
4. **Asset & Monitoring Endpoints:** Centrally configures CDN URLs for application dashboard icons and in-cluster Blackbox Exporter `Probe` manifests.
5. **Grafana Dashboard Provisioning (`1.3.0+`):** Centrally renders `GrafanaDashboard` CRs from local `dashboards/*.json` files or inline/remote sources (`url`, `grafanaCom`, `oci`, `configMapRef`, `json`, `jsonnet`) with folder validation and filename-keyed overrides.

---

## Global Values Reference

Library values are inherited via Helm's `global` dictionary, allowing values set in a parent chart or root `values.yaml` to cascade automatically:

```yaml
global:
    cluster: 'cl01tl'
    domain: '.alexlebens.dev'
    tailscaleDomain: '.boreal-beaufort.ts.net'
    iconUrl: 'https://cdn.jsdelivr.net/gh/selfhst/icons/webp/'
    blackboxUrl: 'blackbox.blackbox.svc.cluster.local:9115'
```

| Key                      | Type   | Default                                             | Purpose                                                                  |
| :----------------------- | :----- | :-------------------------------------------------- | :----------------------------------------------------------------------- |
| `global.cluster`         | string | `"cl01tl"`                                          | Active cluster name; the matching entry in `probe.probers` is internal.  |
| :----------------------- | :----- | :-------------------------------------------------- | :----------------------------------------------------------------------- |
| `global.domain`          | string | `".alexlebens.dev"`                                 | Default public base domain suffix.                                       |
| `global.tailscaleDomain` | string | `".boreal-beaufort.ts.net"`                         | Base domain suffix for internal MagicDNS / Tailscale nodes.              |
| `global.iconUrl`         | string | `"https://cdn.jsdelivr.net/gh/selfhst/icons/webp/"` | Selfh.st icons CDN base path for application dashboards (e.g. Homepage). |
| `global.blackboxUrl`     | string | `"blackbox.blackbox.svc.cluster.local:9115"`        | In-cluster Blackbox Exporter service endpoint.                           |

---

## Template Reference

The following named templates are defined in `_helpers.tpl`:

### 1. Label Helpers

#### `custom.labels` / `custom.selectorLabels`

Renders standard Kubernetes labels based on the release name:

```yaml
app.kubernetes.io/instance: { { .Release.Name } }
app.kubernetes.io/part-of: { { .Release.Name } }
```

### 2. Domain & Routing Helpers

#### `custom.domain`

Resolves `.Values.global.domain`, falling back to `".alexlebens.dev"` if unset:

```yaml
# Evaluates to: .alexlebens.dev
{ { include "custom.domain" . } }
```

#### `custom.tailscaleDomain`

Resolves `.Values.global.tailscaleDomain`, falling back to `".boreal-beaufort.ts.net"`:

```yaml
# Evaluates to: .boreal-beaufort.ts.net
{ { include "custom.tailscaleDomain" . } }
```

#### `custom.defaultHostname`

Combines the release name with the resolved base domain:

```yaml
# If .Release.Name is "bentopdf", evaluates to: bentopdf.alexlebens.dev
{ { include "custom.defaultHostname" . } }
```

### 3. Secret Naming Helpers

#### `custom.defaultOidcSecret`

Returns standard OIDC credential secret name:

```yaml
# If .Release.Name is "gitea", evaluates to: gitea-oidc-secret
{ { include "custom.defaultOidcSecret" . } }
```

#### `custom.defaultOauthProxySecret`

Returns standard OAuth2-Proxy cookie/client secret name:

```yaml
# If .Release.Name is "donetick", evaluates to: donetick-oauth-proxy
{ { include "custom.defaultOauthProxySecret" . } }
```

### 4. Icon & Observability Helpers

#### `custom.iconUrl`

Returns the base CDN URL for dashboard webp icons:

```yaml
{ { include "custom.iconUrl" . } }
```

#### `custom.blackboxUrl`

Returns the internal Kubernetes DNS name of the Blackbox Exporter service:

```yaml
{ { include "custom.blackboxUrl" . } }
```

### 5. Unified Blackbox Probes (`3.0.0+`)

`probe.probers` defines all probers in a single list of `{ name, host }` objects (with an optional `type: "internal" | "external"` override). The entry whose `name` matches `global.cluster` is automatically treated as internal (targeting `probe.internal` via `global.blackboxUrl`), while every other entry is treated as external (targeting `probe.external` via `<host><global.domain>:9115`, or `host` verbatim when it contains `:`). Starting in `3.2.0`, `probe.internalModule` and `probe.externalModule` override the Blackbox module (defaulting to `http_2xx`) and update the generated `Probe` name suffix accordingly:

```yaml
global:
    cluster: 'cl02tl' # flips cl02tl to internal and cl01tl to external

probe:
    probers:
        - name: 'cl01tl'
          host: 'blackbox-cl01tl'
        - name: 'cl02tl'
          host: 'blackbox-cl02tl'
    internal: ''
    external: ''
    internalModule: 'http_2xx'
    externalModule: 'http_2xx'
```

### 6. Grafana Dashboard Provisioning (`1.3.0+`)

#### `custom.grafanaDashboards`

Renders one `grafana.integreatly.org/v1beta1` `GrafanaDashboard` resource per `dashboards/*.json` file in a parent chart. In the parent chart, reduce `templates/grafana-dashboard.yaml` to a single line:

```yaml
{{- include "custom.grafanaDashboards" . }}
```

Configuration under `common-helpers.grafanaDashboard` controls shared defaults and optional per-dashboard overrides keyed by filename (without `.json`):

| Key                         | Type    | Default                                  | Description                                                                                                                                                                                                                                                                                                                                |
| :-------------------------- | :------ | :--------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `enabled`                   | boolean | `true`                                   | Default enabled state for dashboards (`hasKey` semantics; set `false` per entry to suppress a file).                                                                                                                                                                                                                                       |
| `namespace`                 | string  | `"grafana-operator"`                     | Target namespace for rendered `GrafanaDashboard` CRs.                                                                                                                                                                                                                                                                                      |
| `folder`                    | string  | `"applications"`                         | Default folder enum (`overview`, `hardware`, `kubernetes`, `networking`, `storage`, `platform`, `applications`, `iot`), mapped to `folderUID: grafana-folder-<folder>`.                                                                                                                                                                    |
| `folderUID`                 | string  | `""`                                     | Explicit `spec.folderUID` override (takes precedence over `folder`).                                                                                                                                                                                                                                                                       |
| `folderRef`                 | string  | `""`                                     | Explicit `spec.folderRef` override (highest folder precedence).                                                                                                                                                                                                                                                                            |
| `resyncPeriod`              | string  | `"6h"`                                   | Grafana Operator reconciliation interval.                                                                                                                                                                                                                                                                                                  |
| `instanceSelector`          | object  | `{ matchLabels: { app: grafana-main } }` | Target Grafana instance label selector.                                                                                                                                                                                                                                                                                                    |
| `allowCrossNamespaceImport` | boolean | unset                                    | Optional `spec.allowCrossNamespaceImport`.                                                                                                                                                                                                                                                                                                 |
| `suspend`                   | boolean | unset                                    | Optional `spec.suspend`.                                                                                                                                                                                                                                                                                                                   |
| `labels` / `annotations`    | object  | `{}`                                     | Extra metadata merged (`item` over top-level defaults).                                                                                                                                                                                                                                                                                    |
| `<dashboard-name>`          | object  | `{}`                                     | Per-dashboard overrides matching a `dashboards/<name>.json` filename or defining an inline/remote source (`uid`, `contentCacheDuration`, `datasources`, `plugins`, `variables`, `envs`, `envFrom`, `patch`, `publicSharing`, `url`, `urlAuthorization`, `grafanaCom`, `configMapRef`, `oci`, `json`, `gzipJson`, `jsonnet`, `jsonnetLib`). |

**Local `dashboards/*.json` files (single-chart folder vs per-file overrides):**

```yaml
common-helpers:
    grafanaDashboard:
        folder: platform
        cluster-home:
            folder: overview
        airgradient:
            enabled: true
            folder: iot
            resyncPeriod: 1h
            datasources:
                - inputName: DS_PROMETHEUS
                  datasourceName: kube-prometheus-stack
```

**Remote or inline dashboards (no parent template needed):**

When an entry under `common-helpers.grafanaDashboard.<name>` provides a remote or inline source (`url`, `grafanaCom`, `oci`, `configMapRef`, `json`, `gzipJson`, or `jsonnet`), `common-helpers`'s built-in `grafana-dashboard.yaml` renders it directly without requiring `{{- include "custom.grafanaDashboards" . }}` in the parent chart (and automatically skips duplicate file rendering if both exist).

```yaml
common-helpers:
    grafanaDashboard:
        node-exporter:
            folder: hardware
            grafanaCom:
                id: 1860
                revision: 37
```

---

## How to Use in Another Chart

### 1. Declare Dependency in `Chart.yaml`

Add `common-helpers` to your chart's `dependencies` list:

```yaml
apiVersion: v2
name: my-app
version: 1.0.0
dependencies:
    - name: common-helpers
      version: 2.0.0
      repository: https://alexlebens.github.io/helm-charts/
      # Or OCI registry:
      # repository: oci://harbor.alexlebens.dev/helm-charts
```

Run `helm dependency update` to vendor the library chart into `charts/`.

### 2. Invoke Templates in Kubernetes Manifests

In your template files (e.g., `templates/ingress.yaml` or `templates/externalsecret.yaml`), invoke the templates using `include`:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: {{ .Release.Name }}
  labels:
    {{- include "custom.labels" . | nindent 4 }}
spec:
  rules:
    - host: {{ include "custom.defaultHostname" . }}
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: {{ .Release.Name }}
                port:
                  number: 80
```

---

## Testing

The chart ships `helm-unittest` suites in `charts/common-helpers/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders `ci/probes-values.yaml` and `ci/grafana-dashboard-values.yaml`. Run everything with `mise run check-chart common-helpers` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
- **Helm Documentation:** [Helm Library Charts Documentation](https://helm.sh/docs/topics/library_charts/)
