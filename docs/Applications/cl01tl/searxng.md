---
title: Searxng
description: >-
    SearXNG is a free internet metasearch engine which aggregates results from various search services and databases.
icon: simple/searxng
---

<h1 align="center">Searxng</h1>

<figure markdown="span">
  ![Searxng](/images/logos/searxng.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A free internet metasearch engine which aggregates results from various search services and databases.</figcaption>
</figure>

<div align="center">
  <a href="https://searxng.alexlebens.dev" class="md-button md-button--app">Searxng</a>
</div>

</br>

## Notes

Connected to Firefox as my default search engine.

Also connected to [AI Gateway](./ai-gateway.md) for AI to conduct web search.

Updates based on latest digest.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `22m` CPU / `360Mi` Memory                               |
| **Storage Requested**  | 15Gi Total &mdash; `15Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`searxng.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                       |
| **Observability**      | Blackbox Probe, ServiceMonitor                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `0 10 * * 5`  |
| VolSync Backups | `0 11 * * 5`  |
| VolSync Backups | `25 11 * * *` |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/searxng)
- **App Sources:**
    - [github.com/searxng/searxng](https://github.com/searxng/searxng)
    - [hub.docker.com/r/searxng/searxng](https://hub.docker.com/r/searxng/searxng)
    - [hub.docker.com/r/valkey/valkey](https://hub.docker.com/r/valkey/valkey)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
