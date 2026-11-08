# Guides & Runbooks Template (`docs/Guides/<Category>/<guide>.md`)

Pages under `docs/docs/Guides/` provide step-by-step Standard Operating Procedures (SOPs), upgrades, migrations, and developer quickstarts.

## Automatic Linking to Applications

`mise run sync:docs` automatically matches folder names under `docs/docs/Guides/<Folder>/` against application names in `docs/docs/Applications/cl01tl/<app>.md` (by prefix words, e.g., `OpenBao` -> `openbao.md`, `Talos` -> `talos.md`, `Komodo` -> `komodo.md`) and injects a `## Guides` section into the matching application page.

## Reference Template

````markdown
---
title: <Guide Title>
description: <Brief summary of what this guide accomplishes>
icon: <material/<icon> or simple/<icon>>
---

<h1 align="center"><Guide Title></h1>

</br>

[Application Docs](../../Applications/cl01tl/<app>.md){ .md-button }

<Brief introduction explaining when and why to follow this procedure.>

---

## 1. Prerequisites / Health Check

<Verify cluster or service health before performing changes.>

```bash
# Example verification command
```
````

> [!TIP]
> Highlight shortcuts or safe defaults with `[!TIP]` or `[!NOTE]`.

---

## 2. Step-by-Step Procedure

### Step 1: <Action>

```bash
# Command or configuration
```

### Step 2: <Action>

```yaml
# Configuration snippet
```

---

## 3. Verification & Troubleshooting

Verify the changes succeeded:

```bash
# Verification command
```

```

```
