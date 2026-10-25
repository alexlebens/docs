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

LanguageTool is an open-source grammar, style, and spell checking engine supporting English, Spanish, French, German, and over 20 other languages. It detects complex grammatical mistakes, contextual typos, and stylistic issues that traditional dictionary spell checkers miss.

In the cluster, LanguageTool is deployed as a backend microservice to provide proofreading services for personal productivity applications, text editors (such as Zettlr), and browser extension integrations without relying on external cloud grammar services.

### Key Features

- **Multi-Language Proofreading:** Provides rule-based and statistical grammar, style, and spell checking for dozens of languages.
- **FastText Language Detection:** Leverages FastText models (`lid.176.bin`) to accurately detect input languages automatically.
- **N-gram Support:** Configured to support n-gram statistical language models mounted under `/ngrams` to identify word confusion and context errors.
- **REST API:** Exposes standard LanguageTool HTTP API endpoints (`/v2/check`, `/v2/languages`, `/v2/healthcheck`) consumed by local apps and browser extensions.
- **Observability & Probes:** Monitored across external and internal Blackbox probe targets with automated health checks on `/v2/healthcheck`.

## Deployed Resources

| Component              | Details                                                       |
| ---------------------- | ------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `850Mi` Memory                                    |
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

- **Version:** `6.8`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/languagetool)
- **App Sources:**
    - [github.com/languagetool-org/languagetool](https://github.com/languagetool-org/languagetool)
    - [github.com/Erikvl87/docker-languagetool](https://github.com/Erikvl87/docker-languagetool)
    - [hub.docker.com/r/erikvl87/languagetool](https://hub.docker.com/r/erikvl87/languagetool)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
