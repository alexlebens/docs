---
title: Navidrome
description: >-
    Navidrome is an open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.
icon: material/music-box
---

<h1 align="center">Navidrome</h1>

<figure markdown="span">
  ![Navidrome](../images/logos/navidrome.webp){ width="300" .no-image-shadow }
  <figcaption>An open source web-based music collection server and streamer. It gives you freedom to listen to your music collection from any browser or mobile device.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/bfit82l8b0gsgf?orgId=1" class="md-button md-button--primary">Grafana Dashboard</a>
  <a href="https://navidrome.alexlebens.net" class="md-button md-button--primary">Navidrome</a>
  <a href="https://feishin.alexlebens.net" class="md-button md-button--primary">Feishin</a>
  <a href="https://feishin.alexlebens.net" class="md-button md-button--primary">Open App 1</a>
  <a href="https://navidrome.alexlebens.net" class="md-button md-button--primary">Open App 2</a>
</div>

</br>

## Notes

Music server that uses the subsonic protocol.

Chart also deploys a web client of [Feishin](https://github.com/jeffvli/feishin), but I mostly use the desktop app. On Android I use [Symfonium](https://symfonium.app/).

While I can use [Jellyfin](./jellyfin) for music, I prefer separation for dedicated media types.

## Sources

- **Version:** `1.42.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/navidrome)
- **App Sources:**
    - [github.com/navidrome/navidrome](https://github.com/navidrome/navidrome)
    - [github.com/jeffvli/feishin](https://github.com/jeffvli/feishin)
    - [github.com/navidrome/navidrome/pkgs/container/navidrome](https://github.com/navidrome/navidrome/pkgs/container/navidrome)
    - [github.com/jeffvli/feishin/pkgs/container/feishin](https://github.com/jeffvli/feishin/pkgs/container/feishin)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
