---
title: Diun
description: >-
    Diun (Docker Image Update Notifier) - Receives notifications and exposes Prometheus metrics when container images are updated on a registry.
icon: material/docker
---

<h1 align="center">Diun</h1>

<figure markdown="span">
  ![Diun](../images/logos/diun.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Docker Image Update Notifier - Scans running Kubernetes cluster pods and registries to detect outdated images.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/d/diun/diun?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Diun analyzes pods running in the Kubernetes cluster using the `kubernetes` provider, extracts their container images, and checks remote registries (Docker Hub, GHCR, etc.) for newer image digests or tags.

- Acts as a cluster-level runtime fallback for Renovate to catch any unmanaged, pinned, or out-of-date container images.
- Scans run on a scheduled interval (`0 */6 * * *`) with persistent state stored on a Ceph block PVC to prevent duplicate alerts.
- Configured with native Prometheus metrics on port `9090` scraped via `ServiceMonitor` into Grafana.
- Notifications for updated images are delivered automatically to Ntfy (`cl01tl/ntfy/topics > diun`) with credentials stored in OpenBao.

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `4.33.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/diun)
- **App Sources:**
    - [github.com/crazy-max/diun](https://github.com/crazy-max/diun)
    - [hub.docker.com/r/crazymax/diun](https://hub.docker.com/r/crazymax/diun)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
