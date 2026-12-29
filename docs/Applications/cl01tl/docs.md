---
title: Docs
description: >-
    Site made with Zensical for hosting documentation on my homelab.
icon: material/book-multiple
---

<h1 align="center">Docs</h1>

<figure markdown="span">
  ![Docs](/images/logos/docs.svg){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A site made with Zensical for hosting documentation on my homelab.</figcaption>
</figure>

<div align="center">
  <a href="https://docs.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://docs.alexlebens.dev" class="md-button md-button--app">Docs</a>
</div>

</br>

!!! note "Tracking With Rybbit"

    This collects analytics and sent to Rybbit at [rybbit.alexlebens.dev](https://rybbit.alexlebens.dev/)

## Notes

Its this very site!

Personal documentation site hosting architecture notes, infrastructure manifests, and application configurations for the homelab. Built with [Zensical](https://zensical.org) (the modern successor to Material for MkDocs) and served via Python web server.

### Key Features

- **Static Generation & Engine:** Built using Zensical with custom Material markdown extensions, alerts, mermaid diagrams, and interactive components.
- **Runtime & Deployment:** Deployed with 3 rolling replicas behind Traefik Gateway (`docs.alexlebens.dev`) and Cloudflare Tunnel (`cloudflared`).
- **Security & Hardening:** Enforces `seccompProfile: { type: RuntimeDefault }`, non-root execution (`runAsNonRoot: true`, UID/GID `1000`), dropped Linux capabilities (`drop: [ALL]`), and a read-only root filesystem.
- **CI/CD:** Managed via **GitLab CI** (`.gitlab-ci.yml`) on the Kubernetes runner, with versioning handled by
  `python-semantic-release` and production images built with the shared `buildkitd` service in `gitlab` and published to
  Harbor (`harbor.alexlebens.dev/images/docs`).
- **Monitoring & Observability:** Synthetic health probes monitored by Blackbox exporter (`common-helpers`) both internally (`http://docs.docs:80`) and externally (`https://docs.alexlebens.dev`), plus client-side analytics sent to [Rybbit](./rybbit.md).

## Deployed Resources

| Component              | Details                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `250Mi` Memory                                                               |
| **Connectivity**       | HTTPRoute via traefik-gateway (`docs.alexlebens.dev`), Cloudflare Tunnel (`cloudflared`) |
| **Observability**      | Blackbox Probe, ServiceMonitor                                                           |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.91.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/docs)
- **App Sources:**
    - [gitlab.alexlebens.dev/homelab/docs](https://gitlab.alexlebens.dev/homelab/docs)
    - [zensical.org/](https://zensical.org/)
    - [harbor.alexlebens.dev/harbor/projects/11/repositories/docs](https://harbor.alexlebens.dev/harbor/projects/11/repositories/docs)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
