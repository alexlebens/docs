---
title: S3 Exporter
description: >-
    S3 bucket exporter exposing metrics size and number of objects.
icon: material/server-network
---

<h1 align="center">S3 Exporter</h1>

<figure markdown="span">
  ![S3 Exporter](../images/logos/amazon-s3.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An S3 bucket exporter exposing metrics size and number of objects.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/bfoyfhbwqqwaof?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Mostly to monitor storage consumption.

## Sources

- **Version:** `1.0.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/s3-exporter)
- **App Sources:**
    - [github.com/molu8bits/s3bucket_exporter](https://github.com/molu8bits/s3bucket_exporter)
    - [hub.docker.com/r/molu8bits/s3bucket_exporter](https://hub.docker.com/r/molu8bits/s3bucket_exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
