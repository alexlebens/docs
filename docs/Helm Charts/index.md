---
title: Helm Charts
description: Custom Helm charts for deploying applications and infrastructure across Kubernetes clusters.
icon: simple/helm
---

<h1 align="center">Helm Charts</h1>

<figure markdown="span">
  ![Helm](/images/logos/helm.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Helm](/images/logos/helm-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Custom Helm charts designed for declarative GitOps deployments in Kubernetes.</figcaption>
</figure>

<div align="center">
  <a href="https://gitlab.alexlebens.dev/homelab/helm-charts" class="md-button md-button--primary">View on GitLab</a>
  <a href="https://alexlebens.github.io/helm-charts/" class="md-button">Chart Repository</a>
</div>

</br>

## Overview

This repository hosts a curated collection of custom Helm charts used across my homelab infrastructure and GitOps deployments. Instead of deploying raw manifests or overly bloated upstream charts with thousands of unused options, these charts provide opinionated, homelab tailored Kubernetes abstractions designed around security, observability, and automatic secret management.

All charts in this repository follow these operational standards:

- **Automated CI/CD:** Charts are validated with `helm lint`, schema-checked with `kubeconform`, security-scanned with `trivy`, tested, packaged, and released automatically via GitLab CI/CD pipelines.
- **Dependency Automation:** Fully monitored and kept up-to-date with Renovate for both upstream container image tags and base chart dependencies.
- **GitOps Readiness:** Built specifically to integrate cleanly with ArgoCD, supporting declarative configurations without unexpected drift.
- **Rootless & Hardened Defaults:** Pods run as non-root users (`runAsNonRoot: true`, `readOnlyRootFilesystem: true`, capabilities dropped) by default wherever supported.

---

## Getting Started

Charts are published to three registries:

| Registry                         | Role               | URL                                                                     |
| :------------------------------- | :----------------- | :---------------------------------------------------------------------- |
| **Harbor OCI**                   | Primary            | `oci://harbor.alexlebens.dev/helm-charts`                               |
| **GitLab Helm Package Registry** | Backup             | `https://gitlab.alexlebens.dev/api/v4/projects/26/packages/helm/stable` |
| **GitHub Pages / Releases**      | Public / DR Backup | `https://alexlebens.github.io/helm-charts/`                             |

### 1. Harbor OCI (Primary)

```bash
helm install <release> oci://harbor.alexlebens.dev/helm-charts/<chart> --version <version>
```

### 2. GitLab Helm Package Registry (Backup)

```bash
helm repo add alexlebens-gitlab https://gitlab.alexlebens.dev/api/v4/projects/26/packages/helm/stable
helm repo update
helm search repo alexlebens-gitlab
```

### 3. GitHub Pages (Public / DR Backup)

To use the public GitHub Pages mirror:

```bash
helm repo add alexlebens https://alexlebens.github.io/helm-charts/
helm repo update
helm search repo alexlebens
```

### 4. GitOps / ArgoCD Usage

In an ArgoCD `Application` or `ApplicationSet`, reference the primary Harbor OCI registry using Helm source specifications:

```yaml
spec:
    source:
        repoURL: oci://harbor.alexlebens.dev/helm-charts
        targetRevision: 9.0.0 # Pin to specific chart release
        chart: postgres-cluster
        helm:
            valuesObject:
                # Your custom values
```

---

## Architectural Patterns

Across the charts in this collection, several consistent design patterns are applied:

### ExternalSecrets & OpenBao Integration

Rather than hardcoding credentials or committing plaintext secrets into Git, charts natively support [External Secrets Operator](https://external-secrets.io/) backed by [OpenBao](https://openbao.org/).

- Sensitive values such as S3 access keys, Cloudflare tunnel tokens, and OIDC client secrets are resolved dynamically at deployment time.
- Standardized secret path conventions (e.g., `/cl01tl/<service>/...` or `/ps02sn/<service>/...`) enable predictable key mappings across clusters.
- Existing Secret fallback options are provided if ExternalSecrets is disabled.

### Centralized Templating with `common-helpers`

Several application charts leverage `common-helpers`, a shared Helm library chart. This enforces:

- Standardized `app.kubernetes.io/*` labeling across all resources.
- Consistent base domain resolution (`.alexlebens.dev` and Tailscale domains).
- Uniform secret naming conventions across services.
- Shared CDN lookups for dashboard icons via `selfhst/icons`.

### Built-in Observability & Alerting

Observability is treated as a first-class citizen:

- Workloads export Prometheus metrics natively or through lightweight sidecar exporters (e.g., `redis_exporter` in `valkey`).
- Automated `ServiceMonitor` or `PodMonitor` resources are provisioned for Prometheus scraping.
- Production-ready `PrometheusRule` alerts are packaged directly inside charts, pre-tuned to avoid homelab alert fatigue.

---

## Available Charts

| Chart                                           | Type        | Latest Version | Description                                                                                                |
| :---------------------------------------------- | :---------- | :------------- | :--------------------------------------------------------------------------------------------------------- |
| [**`cloudflared`**](./cloudflared.md)           | Application | `4.5.2`        | High-availability Cloudflare Tunnel daemon with Prometheus monitoring and Blackbox probes.                 |
| [**`common-helpers`**](./common-helpers.md)     | Library     | `0.6.0`        | Shared Helm template library providing standard labels, domain helpers, and secret naming.                 |
| [**`pocket-id-client`**](./pocket-id-client.md) | Application | `0.2.4`        | Declarative OIDC client management for Pocket ID (OAuth2-Proxy sidecars & native OIDC apps).               |
| [**`postgres-cluster`**](./postgres-cluster.md) | Application | `9.0.0`        | Versionless CloudNativePG cluster with ClusterImageCatalog, in-place upgrades, S3 backups & PgBouncer.     |
| [**`s3-bucket`**](./s3-bucket.md)               | Application | `0.8.0`        | Unified S3 bucket subchart with ExternalSecret integration, multi-tier Rclone DR backups, and Ntfy alerts. |
| [**`valkey`**](./valkey.md)                     | Application | `1.4.2`        | High-performance Valkey in-memory cache/store with Ceph block persistence & alerting rules.                |
| [**`volsync-target`**](./volsync-target.md)     | Application | `2.4.0`        | PersistentVolumeClaim backup and disaster recovery orchestrator powered by VolSync and Restic.             |

---

## Sources & Links

- **Repository:** [gitlab.alexlebens.dev/homelab/helm-charts](https://gitlab.alexlebens.dev/homelab/helm-charts)
- **GitLab Helm Registry (Backup):** [project 26 packages](https://gitlab.alexlebens.dev/api/v4/projects/26/packages/helm/stable)
- **GitHub Mirror / Pages:** [alexlebens.github.io/helm-charts](https://alexlebens.github.io/helm-charts/)
- **Infrastructure GitOps Configs:** [gitea.alexlebens.dev/alexlebens/infrastructure](https://gitea.alexlebens.dev/alexlebens/infrastructure)
- **License:** Apache License 2.0
