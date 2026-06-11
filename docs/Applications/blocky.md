---
title: Blocky
description: >-
  Blocky is a DNS proxy and ad-blocker for the local network written in Go with
  following features.
icon: simple/adblock
---

<h1 align="center">Blocky</h1>

<figure markdown="span">
  ![Blocky](../images/logos/blocky.webp){ width="300" .no-image-shadow }
  <figcaption>A DNS proxy and ad-blocker for the local network written in Go with following features.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/afiq277mq7mkge?orgId=1" class="md-button md-button--primary">Grafana Dashboard</a>
</div>

</br>

# Notes

Very fast and declarative config DNS with built-in ad blocking. Used for local domain name configuration as well.

Deployments in cluster, on RaspberryPis, and the PiBox. Cluster and Tailscale use the cluster endpoint, clients use the RaspberyPis, and home network used the PiBox.

DNS over TLS to Cloudflare servers and somewhat aggressive blocking.
