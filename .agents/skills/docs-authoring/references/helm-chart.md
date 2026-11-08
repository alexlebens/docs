# Helm Chart Page Template (`docs/Helm Charts/<chart>.md`)

Pages under `docs/docs/Helm Charts/` document reusable library and application Helm charts maintained in the sibling [`helm-charts/`](file:///Users/alexlebens/projects/helm-charts) repository.

## Reference Template

````markdown
---
title: <chart-name>
description: <Concise summary of the Helm chart's purpose and features.>
icon: <simple/<icon> or material/<icon>>
---

<h1 align="center"><chart-name></h1>

<figure markdown="span">
  ![<Chart Title>](/images/logos/<logo>.webp){ width="220" loading=lazy .no-image-shadow }
  <figcaption><Caption summarizing what the subchart/chart provides.></figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/<chart-name>" class="md-button md-button--primary">Chart Source</a>
  <a href="../Infrastructure/Configuration/<related-doc>.md" class="md-button"><Related Architecture></a>
</div>

</br>

## Overview

<High-level explanation of the problem the chart solves and how it integrates with OpenBao, ExternalSecrets, Prometheus, or storage tiers.>

### Key Capabilities

- **<Capability 1>:** <Explanation>
- **<Capability 2>:** <Explanation>

---

## Architecture

```mermaid
flowchart TD
    A["Application Pod"] --> B["Managed Resource"]
```
````

---

## Usage in Application Helm Charts

Add `<chart-name>` to `Chart.yaml`:

```yaml
dependencies:
    - name: <chart-name>
      repository: oci://harbor.alexlebens.dev/helm-charts
      version: <x.y.z>
```

Configure values in `values.yaml`:

```yaml
<chart-name>:
    enabled: true
```

---

## Configuration / Mounted Secrets Reference

| Key / Parameter | Description | Example / Default |
| --------------- | ----------- | ----------------- |
| `<key>`         | <Details>   | `<example>`       |

---

## Sources & Links

- **Repository:** [gitea.alexlebens.dev/alexlebens/helm-charts](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/<chart-name>)
- **OCI Registry:** `oci://harbor.alexlebens.dev/helm-charts/<chart-name>`

```

```
