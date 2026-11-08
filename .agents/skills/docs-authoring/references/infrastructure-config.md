# Infrastructure Configuration Page Template (`docs/Infrastructure/Configuration/<topic>.md`)

Pages under `docs/docs/Infrastructure/Configuration/` document cross-cutting platform architecture, networking, storage tiering, host provisioning, and CI/CD pipelines.

## Reference Template

````markdown
---
title: <Architecture / Configuration Title>
description: <Summary of the infrastructure subsystem, topology, and control plane>
icon: <material/<icon> or simple/<icon>>
---

<h1 align="center"><Architecture / Configuration Title></h1>

<figure markdown="span">
  ![<Logo>](/images/logos/<logo>.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption><Brief caption describing the infrastructure subsystem.></figcaption>
</figure>

</br>

## Overview & Topology

<Explanation of the architecture, design goals, and component breakdown.>

```mermaid
flowchart TD
    subgraph ControlPlane["Control Plane"]
        A["Component A"] --> B["Component B"]
    end
```
````

---

## Naming Conventions / Reference Matrix

| Identifier | Role   | Details   |
| :--------- | :----- | :-------- |
| `<id>`     | <Role> | <Details> |

> [!NOTE]
> Use GitHub-style alerts (`[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`) to call out key design constraints or operational caveats.

---

## Implementation & Configuration Details

### 1. <Step or Subsystem 1>

<Explanation and code blocks>

```yaml
# Example configuration
```

```

```
