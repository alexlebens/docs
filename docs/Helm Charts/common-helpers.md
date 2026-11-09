---
title: common-helpers
description: Reusable Helm library chart providing standardized labels, domain helpers, and secret conventions.
icon: material/code-braces
---

<h1 align="center">common-helpers</h1>

<figure markdown="span">
  ![Kubernetes Logo](/images/logos/kubernetes.webp){ width="180" loading=lazy .no-image-shadow }
  <figcaption>Reusable Helm library chart providing standardized labels, domain helpers, and secret naming.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers" class="md-button md-button--primary">Chart Source</a>
  <a href="https://helm.sh/docs/topics/library_charts/" class="md-button">Helm Library Charts</a>
</div>

</br>

## Overview

`common-helpers` is a Helm **library chart** (`type: library`). Unlike application charts, library charts do not render Kubernetes manifests directly. Instead, they define reusable named templates (Go templates) and shared defaults that other charts can import as a dependency.

The goal of `common-helpers` is to eliminate boilerplate and maintain consistency across all homelab charts for:

1. **Kubernetes Standard Labels:** Enforces uniform instance and part-of labels for ArgoCD and Prometheus selectors.
2. **Domain & Hostname Resolution:** Dynamically constructs FQDNs using centralized domain overrides (both public `.alexlebens.dev` and private Tailscale `.boreal-beaufort.ts.net`).
3. **Secret Naming Conventions:** Standardizes secret names for OpenID Connect (OIDC) and OAuth2-Proxy credentials across microservices.
4. **Asset & Monitoring Endpoints:** Centrally configures CDN URLs for application dashboard icons and in-cluster Blackbox Exporter endpoints.

---

## Global Values Reference

Library values are inherited via Helm's `global` dictionary, allowing values set in a parent chart or root `values.yaml` to cascade automatically:

```yaml
global:
    domain: '.alexlebens.dev'
    tailscaleDomain: '.boreal-beaufort.ts.net'
    iconUrl: 'https://cdn.jsdelivr.net/gh/selfhst/icons/webp/'
    blackboxUrl: 'blackbox.blackbox.svc.cluster.local:9115'
```

| Key                      | Type   | Default                                             | Purpose                                                                  |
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
      version: 1.2.1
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

The chart ships `helm-unittest` suites in `charts/common-helpers/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders `ci/probes-values.yaml`. Run everything with `mise run check-chart common-helpers` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
- **Helm Documentation:** [Helm Library Charts Documentation](https://helm.sh/docs/topics/library_charts/)
