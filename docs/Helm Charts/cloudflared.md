---
title: cloudflared
description: High-availability Cloudflare Tunnel daemon for secure inbound traffic without open firewall ports.
icon: simple/cloudflare
---

<h1 align="center">cloudflared</h1>

<figure markdown="span">
  ![Cloudflare Logo](/images/logos/cloudflare.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>High-availability Cloudflare Tunnel daemon connecting Kubernetes services to Cloudflare Edge.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared" class="md-button md-button--primary">Chart Source</a>
  <a href="https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/" class="md-button">Cloudflare Docs</a>
</div>

</br>

## Overview

The `cloudflared` chart deploys the official [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/) client daemon into Kubernetes. It creates an outbound-only connection from your cluster to the Cloudflare Edge, routing inbound HTTPS traffic directly to internal services without exposing public IP addresses, opening router ports, or modifying firewall NAT rules.

Built on top of the [bjw-s common library chart](https://github.com/bjw-s-labs/helm-charts), this chart provides production homelab enhancements out-of-the-box:

- **High Availability (HA):** Deploys 2 replicas by default with pod anti-affinity scheduled across physical nodes (`kubernetes.io/hostname`).
- **Dynamic Secret Management:** Direct integration with External Secrets Operator and OpenBao to securely fetch tunnel tokens without exposing them in Git.
- **Built-in Observability:** Scrapes internal tunnel metrics and includes a preconfigured `PrometheusRule` to alert immediately if tunnels lose edge connectivity.
- **Optional Synthetic Probing:** Native support for the Prometheus Operator `Probe` CRD, allowing a cluster-internal Blackbox Exporter to continuously verify edge ingress uptime.
- **Hardened Security:** Runs as non-root user `65532` (`nonroot`), drops all Linux capabilities, and enforces a read-only root filesystem.

---

## Architecture & Workload Layout

```
                  ┌──────────────────────┐
                  │   Cloudflare Edge    │
                  └──────────┬───────────┘
                             │ Outbound TLS Tunnel
              ┌──────────────┴──────────────┐
              ▼                             ▼
   ┌────────────────────┐        ┌────────────────────┐
   │ cloudflared Pod 1  │        │ cloudflared Pod 2  │
   │ (Worker Node 1)    │        │ (Worker Node 2)    │
   └──────────┬─────────┘        └──────────┬─────────┘
              │                             │
              └──────────────┬──────────────┘
                             ▼
                    Internal Cluster Svc
                 (e.g., Traefik / Cilium)
```

---

## Configuration Reference

### Core Parameters

| Parameter                   | Type    | Default  | Description                                                                                  |
| :-------------------------- | :------ | :------- | :------------------------------------------------------------------------------------------- |
| `replicas`                  | integer | `2`      | Number of tunnel daemon replicas. Cloudflare recommends at least 2 for seamless updates.     |
| `protocol`                  | string  | `"auto"` | Transport protocol to Cloudflare edge. Options: `auto`, `http2`, `quic`.                     |
| `extraArgs`                 | list    | `[]`     | Additional command-line flags passed to `cloudflared tunnel run`.                            |
| `affinity`                  | object  | `{}`     | Custom pod affinity/anti-affinity. Defaults to soft pod anti-affinity across node hostnames. |
| `resources.requests.cpu`    | string  | `"1m"`   | Minimum CPU request.                                                                         |
| `resources.requests.memory` | string  | `"20Mi"` | Minimum RAM request.                                                                         |

### Secret Management

The chart supports two methods for passing the tunnel run token:

| Parameter                              | Type    | Default                 | Description                                                                          |
| :------------------------------------- | :------ | :---------------------- | :----------------------------------------------------------------------------------- |
| `secret.externalSecret.enabled`        | boolean | `true`                  | Create an `ExternalSecret` resource to retrieve the tunnel token from OpenBao/Vault. |
| `secret.externalSecret.store.name`     | string  | `"openbao"`             | Target `ClusterSecretStore` name.                                                    |
| `secret.externalSecret.store.path`     | string  | `"/cloudflare/tunnels"` | Vault/OpenBao secret engine path.                                                    |
| `secret.externalSecret.store.property` | string  | `"token"`               | JSON property containing the tunnel run token.                                       |
| `secret.existingSecret.name`           | string  | `"cloudflared-secret"`  | Name of pre-existing Kubernetes secret if `externalSecret.enabled: false`.           |
| `secret.existingSecret.key`            | string  | `"cf-tunnel-token"`     | Secret key containing the token.                                                     |

### Monitoring & Alerts

| Parameter                        | Type    | Default                    | Description                                                             |
| :------------------------------- | :------ | :------------------------- | :---------------------------------------------------------------------- |
| `metrics.enabled`                | boolean | `true`                     | Expose metrics on port `2000` (`/metrics`).                             |
| `metrics.prometheusRule.enabled` | boolean | `true`                     | Deploy a PrometheusRule alerting on tunnel downtime.                    |
| `metrics.prometheusRule.rules`   | list    | _See below_                | Alert definitions evaluated by Prometheus Operator.                     |
| `probe.enabled`                  | boolean | `false`                    | Deploy a Prometheus Operator `Probe` CRD targeting a Blackbox Exporter. |
| `probe.proberUrl`                | string  | `"blackbox-cloudflare..."` | URL of the Blackbox Exporter service.                                   |
| `probe.targetUrl`                | string  | `""`                       | External URL to probe via Cloudflare.                                   |

Default alerting rule included in the chart:

- **`CloudflaredDown`**: Triggers with `severity: critical` when `cloudflared_tunnel_active == 0` for more than 1 minute.

---

## Examples

### 1. Standard Production Deployment (ExternalSecrets + OpenBao)

This is the standard homelab deployment used in GitOps. It automatically fetches the tunnel token from OpenBao and enables Prometheus alerting:

```yaml
# values.yaml
replicas: 2
protocol: auto

secret:
    externalSecret:
        enabled: true
        store:
            name: openbao
            path: /cloudflare/tunnels
            property: token

metrics:
    enabled: true
    prometheusRule:
        enabled: true
        labels:
            release: kube-prometheus-stack

resources:
    requests:
        cpu: 10m
        memory: 32Mi
    limits:
        memory: 128Mi
```

### 2. Deployment with Blackbox Ingress Probing

Enable synthetic probing using an in-cluster Blackbox Exporter to monitor the ingress endpoint through Cloudflare's public edge:

```yaml
# values.yaml
replicas: 2

secret:
    externalSecret:
        enabled: true
        store:
            name: openbao
            path: /cloudflare/tunnels
            property: homelab-tunnel-token

probe:
    enabled: true
    interval: 60s
    scrapeTimeout: 10s
    module: http_2xx
    proberUrl: blackbox-exporter.monitoring.svc.cluster.local:9115
    targetUrl: https://health.alexlebens.dev/healthz
    labels:
        release: kube-prometheus-stack
```

### 3. Using Pre-Existing Secret (Without ExternalSecrets)

If you manage Kubernetes secrets manually or via Sealed Secrets:

```bash
kubectl create secret generic cloudflared-token \
  --from-literal=cf-tunnel-token="eyJhIjoiNj..."
```

```yaml
# values.yaml
secret:
    externalSecret:
        enabled: false
    existingSecret:
        name: cloudflared-token
        key: cf-tunnel-token
```

---

## Testing

The chart ships `helm-unittest` suites in `charts/cloudflared/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders `ci/probe-values.yaml`. Run everything with `mise run check-chart cloudflared` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
- **Upstream Binary:** [github.com/cloudflare/cloudflared](https://github.com/cloudflare/cloudflared)
- **Container Image:** [hub.docker.com/r/cloudflare/cloudflared](https://hub.docker.com/r/cloudflare/cloudflared)
- **Base Library:** [bjw-s common chart](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/library/common)
