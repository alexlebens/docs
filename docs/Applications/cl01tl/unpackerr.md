---
title: Unpackerr
description: >-
    Extracts downloads for Radarr, Sonarr, Lidarr, Readarr, and/or a Watch folder - Deletes extracted files after import.
icon: material/archive
---

<h1 align="center">Unpackerr</h1>

<figure markdown="span">
  ![Unpackerr](/images/logos/unpackerr.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Extracts downloads for Radarr, Sonarr, Lidarr, Readarr, and/or a Watch folder - Deletes extracted files after import.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/cfoyfwn2pokqoc?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Some people like to make their files bundled in a zip or tar or something. This makes those not so.

## Deployed Resources

| Component              | Details                              |
| ---------------------- | ------------------------------------ |
| **Compute (Requests)** | `10m` CPU / `10Mi` Memory            |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (nfs-client) |
| **Observability**      | ServiceMonitor                       |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.16.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/unpackerr)
- **App Sources:**
    - [github.com/Unpackerr/unpackerr](https://github.com/Unpackerr/unpackerr)
    - [hub.docker.com/r/golift/unpackerr](https://hub.docker.com/r/golift/unpackerr)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
