---
title: Kubernetes Cloudflare DDNS
description: >-
    This is a simple Kubernetes cronjob which can be used for updating a DNS record on Cloudflare.
icon: simple/cloudflare
---

<h1 align="center">Kubernetes Cloudflare DDNS</h1>

<figure markdown="span">
  ![Kubernetes Cloudflare DDNS](../images/logos/cloudflare.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A simple Kubernetes cronjob which can be used for updating a DNS record on Cloudflare.</figcaption>
</figure>

</br>

## Notes

Cloudflare manages the domains for alexlebens.net, this ensures that the IP address the domain points to is the one assigned by the ISP to the home/network device.

## Sources

- **Version:** `v2.0.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kubernetes-cloudflare-ddns)
- **App Sources:**
    - [github.com/kubitodev/kubernetes-cloudflare-ddns](https://github.com/kubitodev/kubernetes-cloudflare-ddns)
    - [hub.docker.com/r/kubitodev/kubernetes-cloudflare-ddns](https://hub.docker.com/r/kubitodev/kubernetes-cloudflare-ddns)
    - [github.com/bjw-s/helm-charts/blob/main/charts/other/app-template/values.yaml](https://github.com/bjw-s/helm-charts/blob/main/charts/other/app-template/values.yaml)
