---
title: valkey
description: High-performance, open-source key-value datastore and cache with TopoLVM local persistence and built-in alerts.
icon: simple/redis
---

<h1 align="center">valkey</h1>

<figure markdown="span">
  <img src="https://cdn.jsdelivr.net/gh/selfhst/icons/webp/valkey.webp" width="160" alt="Valkey Logo" class="no-image-shadow" />
  <figcaption>High-performance in-memory key-value datastore and caching engine powered by Valkey.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey" class="md-button md-button--primary">Chart Source</a>
  <a href="https://valkey.io/" class="md-button">Valkey Project</a>
  <a href="https://github.com/valkey-io/valkey-helm" class="md-button">Upstream Helm Chart</a>
</div>

</br>

## Overview

The `valkey` chart packages [Valkey](https://valkey.io)—the Linux Foundation's open-source, BSD-licensed in-memory key-value data structure store (created as an open alternative to Redis)—tailored with production-ready defaults for Kubernetes homelabs.

Rather than running an unmonitored single-instance cache without persistence, this chart wraps the upstream `valkey-helm` dependency with opinionated infrastructure configurations:

- **Persistent Storage:** Configured for [TopoLVM](../Applications/cl01tl/topolvm.md) thin-provisioned local storage (`local-storage`) to preserve dataset state across restarts with low latency.
- **High Availability Topology:** Deploys a primary node with 2 read replicas by default for failover resilience.
- **Sentinel HA Preset:** `ha.enabled` renders the Sentinel password `ExternalSecret` and `Password` generator, and the chart ships Sentinel and HAProxy defaults (quorum, PDBs, topology spread, resources) that apply once `valkey.sentinel.enabled` and `valkey.haproxy.enabled` are set.
- **Lightweight Health Probes:** Uses in-process `tcpSocket` probes on port `6379` by default to avoid `runc exec` container-fork overhead across high-density nodes.
- **Embedded Metrics Exporter:** Runs `oliver006/redis_exporter` as a lightweight sidecar, exporting detailed engine metrics to Prometheus via `ServiceMonitor`.
- **Preconfigured PrometheusRule Alerts:** Catches critical memory pressure, key evictions, node outages, and background RDB save failures before applications crash.

---

## Configuration Reference

All chart options are organized under the `valkey` root namespace to mirror upstream values:

### Core & Storage

| Parameter                         | Type    | Default              | Description                                         |
| :-------------------------------- | :------ | :------------------- | :-------------------------------------------------- |
| `valkey.image.repository`         | string  | `"valkey/valkey"`    | Valkey container image repository.                  |
| `valkey.image.tag`                | string  | `"9.2.2@sha256:..."` | Pinned image version with digest SHA.               |
| `valkey.replica.replicas`         | integer | `2`                  | Number of read replicas. Set to `0` for standalone. |
| `valkey.persistence.enabled`      | boolean | `true`               | Enable persistent storage for Valkey pods.          |
| `valkey.persistence.storageClass` | string  | `"local-storage"`    | StorageClass for persistent data volumes.           |
| `valkey.persistence.size`         | string  | `"1Gi"`              | Size of persistent data volumes.                    |
| `valkey.nodeSelector`             | object  | `control-plane: ""`  | Pins Valkey pods to control-plane nodes by default. |
| `valkey.tolerations`              | list    | `PreferNoSchedule`   | Tolerates control-plane `PreferNoSchedule` taint.   |

### Health Probes

| Parameter                           | Type   | Default                    | Description                                                   |
| :---------------------------------- | :----- | :------------------------- | :------------------------------------------------------------ |
| `valkey.startupProbe.customProbe`   | object | `tcpSocket` on port `6379` | Startup probe (`periodSeconds: 10`, `failureThreshold: 6`).   |
| `valkey.livenessProbe.customProbe`  | object | `tcpSocket` on port `6379` | Liveness probe (`periodSeconds: 15`, `failureThreshold: 3`).  |
| `valkey.readinessProbe.customProbe` | object | `tcpSocket` on port `6379` | Readiness probe (`periodSeconds: 10`, `failureThreshold: 3`). |

### Metrics & Prometheus Operator

| Parameter                               | Type    | Default | Description                                     |
| :-------------------------------------- | :------ | :------ | :---------------------------------------------- |
| `valkey.metrics.enabled`                | boolean | `true`  | Enable metrics collection via `redis_exporter`. |
| `valkey.metrics.serviceMonitor.enabled` | boolean | `true`  | Create a Prometheus Operator `ServiceMonitor`.  |
| `valkey.metrics.prometheusRule.enabled` | boolean | `true`  | Deploy preconfigured alerting rules.            |

### Sentinel High Availability

| Parameter                 | Type    | Default | Description                                                                                                       |
| :------------------------ | :------ | :------ | :---------------------------------------------------------------------------------------------------------------- |
| `ha.enabled`              | boolean | `false` | Render `<release>-valkey-sentinel` (`ExternalSecret`) and `<release>-valkey-sentinel-password` (`Password`).      |
| `valkey.sentinel.enabled` | boolean | `false` | Deploy the Sentinel StatefulSet (defaults: 3 replicas, `quorum: 2`, `maxUnavailable: 1` PDB, spread by hostname). |
| `valkey.haproxy.enabled`  | boolean | `false` | Deploy HAProxy (defaults: 2 replicas, PDB, spread by hostname) at `<release>-valkey-haproxy:6379`.                |
| `valkey.replica.replicas` | integer | `2`     | Set to `3` for a Valkey master plus two replicas.                                                                 |

Helm cannot set subchart values from templates, so the switches above are set explicitly. Spread selectors match on component labels only, so use one HA release per namespace.

### Included Prometheus Alerts

The chart ships with 4 tuned alerting rules:

1. **`ValkeyDown`** (`severity: error`): Triggers if Valkey cannot be reached by the exporter for 2 minutes (`redis_up == 0`).
2. **`ValkeyMemoryHigh`** (`severity: error`): Triggers if memory consumption exceeds 90% of max allocated capacity for 2 minutes.
3. **`ValkeyKeyEviction`** (`severity: error`): Triggers immediately if keys are actively evicted due to memory pressure (`redis_evicted_keys_total > 0`).
4. **`ValkeyBgSaveFailed`** (`severity: critical`): Triggers if Valkey fails to write its RDB snapshot to disk, which halts incoming writes (`redis_rdb_last_bgsave_status == 0`).

---

## Examples

### Sentinel HA (Valkey + Sentinel + HAProxy)

```yaml
# values.yaml
valkey:
    ha:
        enabled: true
    valkey:
        replica:
            replicas: 3
        sentinel:
            enabled: true
        haproxy:
            enabled: true
```

Applications connect through `<release>-valkey-haproxy:6379`.

### 1. Persistent High-Availability Cache (Default Homelab Setup)

Production setup with Ceph block persistence, 2 read replicas, and Prometheus monitoring:

```yaml
# values.yaml
valkey:
    dataStorage:
        enabled: true
        className: ceph-block
        requestedSize: 2Gi

    replica:
        enabled: true
        replicas: 2
        persistence:
            enabled: true
            storageClass: ceph-block
            size: 2Gi

    resources:
        requests:
            cpu: 10m
            memory: 30Mi

    metrics:
        enabled: true
        serviceMonitor:
            enabled: true
        prometheusRule:
            enabled: true
```

### 2. Lightweight Ephemeral Cache (Single Instance)

For non-critical session caching or temporary job queues (e.g., Nextcloud or Paperless) where data loss on pod restart is acceptable:

```yaml
# values.yaml
valkey:
    replica:
        enabled: false # Single standalone node

    dataStorage:
        enabled: false # In-memory only, no PVC allocated

    resources:
        requests:
            cpu: 5m
            memory: 16Mi
        limits:
            memory: 128Mi

    metrics:
        enabled: true
        serviceMonitor:
            enabled: true
```

---

## Connecting to Valkey

When deployed, the chart exposes standard Kubernetes Services:

- **Primary (Read-Write):** `<release-name>-primary:6379`
- **Replicas (Read-Only):** `<release-name>-replicas:6379`
- **Metrics Endpoint:** `<release-name>-metrics:9121`

---

## Testing

The chart ships `helm-unittest` suites in `charts/valkey/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders its helm-unittest suites. Run everything with `mise run check-chart valkey` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
- **Valkey Official Site:** [valkey.io](https://valkey.io)
- **Valkey Source Code:** [github.com/valkey-io/valkey](https://github.com/valkey-io/valkey)
- **Redis Exporter:** [github.com/oliver006/redis_exporter](https://github.com/oliver006/redis_exporter)
