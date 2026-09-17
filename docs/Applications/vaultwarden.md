---
title: Vaultwarden
description: >-
    Unofficial Bitwarden compatible server written in Rust, formerly known as bitwarden_rs.
icon: simple/vaultwarden
---

<h1 align="center">Vaultwarden</h1>

<figure markdown="span">
  ![Vaultwarden](../images/logos/vaultwarden.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Vaultwarden](../images/logos/vaultwarden-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Passwords manager.</figcaption>
</figure>

<div align="center">
  <a href="https://passwords.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://passwords.alexlebens.dev" class="md-button md-button--app">Passwords</a>
</div>

</br>

## Notes

Sync to browser and Android app. Can also store passkeys, but that defeats their purpose.

Very critical to keep backups of, just like OpenBao.

Also make sure to have regular "hygiene" and maintenance of the login info and rotate passwords.

## Sources

- **Version:** `1.37.3`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/vaultwarden)
- **App Sources:**
    - [github.com/dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden)
    - [github.com/dani-garcia/vaultwarden/pkgs/container/vaultwarden](https://github.com/dani-garcia/vaultwarden/pkgs/container/vaultwarden)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
