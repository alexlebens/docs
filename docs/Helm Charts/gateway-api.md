---
title: gateway-api
description: >-
    Reusable Helm chart packaging official Kubernetes Gateway API CRDs and safe-upgrades admission policies (standard and experimental channels).
icon: simple/kubernetes
---

<h1 align="center">gateway-api</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Packages official Kubernetes Gateway API CRDs (<code>v1.7.0</code>) independently from ingress controllers.</figcaption>
</figure>

</br>

## Overview

`gateway-api` packages the unmodified upstream [Kubernetes Gateway API](https://github.com/kubernetes-sigs/gateway-api) release bundles (`standard-install.yaml` and `experimental-install.yaml`) as a reusable OCI Helm chart hosted in Harbor (`oci://harbor.alexlebens.dev/helm-charts`).

Decoupling Gateway API CRDs from controller bundles like `traefik-crds` prevents version drift across clusters (`cl01tl`, `cl02tl`, etc.) and allows upgrading Gateway API directly when controllers require newer CRD versions (such as Traefik `v3.8.x` requiring `v1.TCPRoute` from Gateway API `v1.7.0`).

## Values

| Key       | Type     | Default      | Description                                                                 |
| :-------- | :------- | :----------- | :-------------------------------------------------------------------------- |
| `enabled` | `bool`   | `true`       | Enable rendering of Gateway API CRDs and `safe-upgrades` admission policies |
| `channel` | `string` | `"standard"` | Release channel to install (`"standard"` or `"experimental"`)               |

## Usage Example

```yaml
dependencies:
    - name: gateway-api
      repository: oci://harbor.alexlebens.dev/helm-charts
      version: 1.0.0
```

```yaml
gateway-api:
    enabled: true
    channel: standard
```

When deploying alongside `traefik`, disable Gateway API CRD management in `traefik-crds`:

```yaml
traefik-crds:
    enabled: true
    traefik: false
    gatewayAPI: false
    gatewayAPIExperimental: false
```

## Sources

- **Chart Version:** `1.0.0`
- **App Version:** `v1.7.0`
- **Chart Source:** [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/gateway-api](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/gateway-api)
- **Upstream:** [github.com/kubernetes-sigs/gateway-api](https://github.com/kubernetes-sigs/gateway-api)
