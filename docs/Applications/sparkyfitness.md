---
title: SparkyFitness
description: >-
    SparkyFitness - Built for Families. Powered by AI. Track food, fitness, water, and health — together.
icon: material/weight-lifter
---

<h1 align="center">SparkyFitness</h1>

<figure markdown="span">
  ![SparkyFitness](../images/logos/sparkyfitness.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Built for Families. Powered by AI. Track food, fitness, water, and health — together.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

Fitness and health tracker with an Android app that syncs for Google Fit integration.

I don't really use it over Google Health right now, but like [Dawarich](./dawarich.md), it's better at least archive my own data.

Features native Model Context Protocol (MCP) support exposed at `/mcp` (`streamable-http`) for AI agents such as LibreChat.

## Sources

- **Version:** `vv1.7.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/sparkyfitness)
- **App Sources:**
    - [github.com/CodeWithCJ/SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness)
    - [github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-server](https://github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-server)
    - [github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-frontend](https://github.com/CodeWithCJ/SparkyFitness/pkgs/container/sparkyfitness-frontend)
    - [github.com/CodeWithCJ/SparkyFitness/tree/main/helm/chart](https://github.com/CodeWithCJ/SparkyFitness/tree/main/helm/chart)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
