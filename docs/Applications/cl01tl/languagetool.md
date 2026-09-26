---
title: LanguageTool
description: >-
    LanguageTool is open-source proofreading software for English, Spanish, French, German, Portuguese, Polish, Dutch, and more than 20 other languages. It finds many errors that a simple spell checker cannot detect.
icon: simple/languagetool
---

<h1 align="center">LanguageTool</h1>

<figure markdown="span">
  ![LanguageTool](/images/logos/languagetool.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![LanguageTool](/images/logos/languagetool-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open-source proofreading software for English, Spanish, French, German, Portuguese, Polish, Dutch, and more than 20 other languages. It finds many errors that a simple spell checker cannot detect.</figcaption>
</figure>

<div align="center">
  <a href="https://languagetool.alexlebens.dev" class="md-button md-button--app">Languagetool</a>
</div>

</br>

## Notes

Provides higher level grammar and spell checking service. Used by Zettlr and a web browser extension.

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `800Mi` Memory                                     |
| **Storage Requested**  | 1Gi Total &mdash; `1Gi` (ceph-block)                          |
| **Connectivity**       | HTTPRoute via traefik-gateway (`languagetool.alexlebens.dev`) |
| **Observability**      | Blackbox Probe                                                |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `15 9 * * *`  |
| VolSync Backups | `45 10 * * 0` |
| VolSync Backups | `45 9 * * 0`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `6.7`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/languagetool)
- **App Sources:**
    - [github.com/languagetool-org/languagetool](https://github.com/languagetool-org/languagetool)
    - [github.com/Erikvl87/docker-languagetool](https://github.com/Erikvl87/docker-languagetool)
    - [hub.docker.com/r/erikvl87/languagetool](https://hub.docker.com/r/erikvl87/languagetool)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
