---
title: Navidrome
description: >-
    Navidrome is an open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.
icon: material/music-box
---

<h1 align="center">Navidrome</h1>

<figure markdown="span">
  ![Navidrome](../images/logos/navidrome.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfoyefnfyrr40e?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://feishin.alexlebens.dev" class="md-button md-button--app">Feishin</a>
  <a href="https://navidrome.alexlebens.dev" class="md-button md-button--app">Navidrome</a>
</div>

</br>

## Notes

Music server that uses the subsonic protocol.

Added plugin for [AudioMuse](https://github.com/NeptuneHub/AudioMuse-AI-NV-plugin) which is a kind of AI music matcher service to generate Instant Mix and Radio for similiar songs. Works with Feishin, Tempus, and Symfonium.

Chart also deploys a web client of [Feishin](https://github.com/jeffvli/feishin), but I mostly use the desktop app. On Android I use [Symfonium](https://symfonium.app/).

While I can use [Jellyfin](./jellyfin) for music, I prefer separation for dedicated media types.

## Sources

- **Version:** `1.42.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/navidrome)
- **App Sources:**
    - [github.com/navidrome/navidrome](https://github.com/navidrome/navidrome)
    - [github.com/jeffvli/feishin](https://github.com/jeffvli/feishin)
    - [github.com/NeptuneHub/AudioMuse-AI](https://github.com/NeptuneHub/AudioMuse-AI)
    - [github.com/NeptuneHub/AudioMuse-AI-NV-plugin](https://github.com/NeptuneHub/AudioMuse-AI-NV-plugin)
    - [github.com/J0R6IT0/navidrome-lyrics-plugin](https://github.com/J0R6IT0/navidrome-lyrics-plugin)
    - [github.com/andykelk/navidrome-ntfy-plugin](https://github.com/andykelk/navidrome-ntfy-plugin)
    - [github.com/navidrome/navidrome/pkgs/container/navidrome](https://github.com/navidrome/navidrome/pkgs/container/navidrome)
    - [github.com/jeffvli/feishin/pkgs/container/feishin](https://github.com/jeffvli/feishin/pkgs/container/feishin)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
