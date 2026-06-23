---
title: Authentik
description: >-
    Authentik is an open-source Identity Provider (IdP) for modern SSO. It supports SAML, OAuth2/OIDC, LDAP, RADIUS, and more, designed for self-hosting from small labs to large production clusters.
icon: simple/authentik
---

<h1 align="center">Authentik</h1>

<figure markdown="span">
  ![Authentik](../images/logos/authentik.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Authentik is an open-source Identity Provider (IdP) for modern SSO. It supports SAML, OAuth2/OIDC, LDAP, RADIUS, and more, designed for self-hosting from small labs to large production clusters.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/bfoyejd39ozr4f?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://auth.alexlebens.dev" class="md-button md-button--primary">Public URL</a>
  <a href="https://authentik.alexlebens.net" class="md-button md-button--app">Authentik</a>
</div>

</br>

## Notes

Available at public, local, and Tailscale endpoints. Apps are configured for their like endpoints.

## Sources

- **Version:** `2025.10.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/authentik)
- **App Sources:**
    - [github.com/goauthentik/authentik](https://github.com/goauthentik/authentik)
    - [github.com/goauthentik/helm](https://github.com/goauthentik/helm)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/cloudflared)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
