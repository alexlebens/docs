---
title: Subwave
description: >-
    Personal internet radio station powered by an agentic AI DJ with Navidrome music integration.
icon: material/radio
---

<h1 align="center">Subwave</h1>

<figure markdown="span">
  ![Subwave](../images/logos/subwave.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A personal internet radio station powered by an agentic AI DJ that curates and talks between tracks from your music library.</figcaption>
</figure>

<div align="center">
  <a href="https://subwave.alexlebens.dev" class="md-button md-button--app">Subwave</a>
</div>

</br>

## Notes

[Subwave](https://github.com/perminder-klair/subwave) is a self-hosted personal internet radio station. Unlike a playlist shuffle, every listener tunes into a single shared Icecast broadcast.

- **AI DJ**: An LLM-driven DJ curates songs, gives intros, checks the weather, announces the time, and interacts with listener song requests in natural language.
- **Speech & Audio**: Built-in Piper and Kokoro TTS engines provide local voice synthesis, with ducking and ending-aware crossfades over music tracks.
- **Library Integration**: Streams music from [Navidrome](./navidrome.md) using the Subsonic API over the internal cluster network (`http://navidrome.navidrome.svc.cluster.local:80`).
- **LLM Integration**: Configured with LiteLLM's OpenAI-compatible endpoint at `http://ollama-router.ollama:11434/v1` (or in-cluster Ollama models).
- **Listening Clients**: Tunable via modern web browsers, PWA, desktop apps, or native mobile apps (iOS & Android) connecting directly to the stream.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `300Mi` Memory                               |
| **Storage Requested**  | 10Gi Total &mdash; `10Gi` (ceph-block)                   |
| **Connectivity**       | HTTPRoute via traefik-gateway (`subwave.alexlebens.dev`) |
| **Authentication**     | Built-in Admin Authentication (OpenBao Secrets)          |
| **Integrations**       | Navidrome (Subsonic API), LiteLLM / Ollama-Router         |
| **Observability**      | Blackbox Probe                                           |

## Schedules & Backups

| Job Type        | Schedule       |
| --------------- | -------------- |
| VolSync Backups | `25 12 * * *`  |
| VolSync Backups | `15 10 * * 0`  |
| VolSync Backups | `15 9 * * 0`   |

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Sources

- **Version:** `1.16.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/subwave)
- **App Sources:**
    - [github.com/perminder-klair/subwave](https://github.com/perminder-klair/subwave)
    - [github.com/perminder-klair/subwave/pkgs/container/subwave-aio](https://github.com/perminder-klair/subwave/pkgs/container/subwave-aio)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
