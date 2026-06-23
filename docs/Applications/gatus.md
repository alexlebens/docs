---
title: Gatus
description: >-
    Gatus is a developer-oriented health dashboard that gives you the ability to monitor your services using HTTP, ICMP, TCP, and even DNS queries as well as evaluate the result of said queries by using a list of conditions on values like the status code, the response time, the certificate expiration, the body and many others.
icon: material/chart-timeline-variant
---

<h1 align="center">Gatus</h1>

<figure markdown="span">
  ![Gatus](../images/logos/gatus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A developer-oriented health dashboard that gives you the ability to monitor your services using HTTP, ICMP, TCP, and even DNS queries as well as evaluate the result of said queries by using a list of conditions on values like the status code, the response time, the certificate expiration, the body and many others.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/afoyesmhi6q68c?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://gatus.alexlebens.net" class="md-button md-button--app">Gatus</a>
</div>

</br>

## Notes

Up time and down notifications for all endpoints, both local and public.

All declarative configuration, will end notifications using [ntfy](./ntfy).

## Sources

- **Version:** `v5.36.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/gatus)
- **App Sources:**
    - [github.com/TwiN/gatus](https://github.com/TwiN/gatus)
    - [github.com/TwiN/gatus/pkgs/container/gatus](https://github.com/TwiN/gatus/pkgs/container/gatus)
    - [github.com/TwiN/helm-charts/tree/master/charts/gatus](https://github.com/TwiN/helm-charts/tree/master/charts/gatus)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
