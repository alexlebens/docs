---
title: ps10rp
description: PiBox server running edge reverse proxy, Git, and core auxiliary services
icon: material/cube-outline
---

# ps10rp

## Overview

`ps10rp` is a [PiBox server](../../Hardware/Raspberry%20Pi/ps10rp.md) deployed to serve standalone edge infrastructure services. It handles external/internal reverse proxy ingress via Traefik, hosts the local Gitea instance, serves the Homepage dashboard, and runs Garage S3 storage.

## Applications

<div class="grid cards" markdown>

- :simple-traefikproxy:{ .lg .middle } **[Traefik](traefik.md)**

    ***

    Edge reverse proxy routing LAN traffic with automated wildcard Let's Encrypt TLS certificates.

    [:octicons-arrow-right-24: View Traefik Documentation](traefik.md)

- :simple-gitea:{ .lg .middle } **[Gitea](gitea.md)**

    ***

    Self-hosted Git service and continuous integration engine hosting infrastructure and configuration repositories.

    [:octicons-arrow-right-24: View Gitea Documentation](gitea.md)

- :simple-homepage:{ .lg .middle } **[Homepage](homepage.md)**

    ***

    Fast, modern application dashboard providing unified status and links for all homelab services.

    [:octicons-arrow-right-24: View Homepage Documentation](homepage.md)

- :material-cube-outline:{ .lg .middle } **[Garage](garage.md)**

    ***

    Lightweight S3-compatible distributed object storage providing local bucket storage.

    [:octicons-arrow-right-24: View Garage Documentation](garage.md)

- :material-wrench-clock:{ .lg .middle } **[Chrony](chrony.md)**

    ***

    Authoritative local NTP/NTS time server running on the PiBox host.

    [:octicons-arrow-right-24: View Chrony Documentation](chrony.md)

- :material-shield-check:{ .lg .middle } **[Blocky](blocky.md)**

    ***

    DNS proxy and ad-blocker instance for localized name resolution.

    [:octicons-arrow-right-24: View Blocky Documentation](blocky.md)

- :simple-cloudflare:{ .lg .middle } **[Cloudflare DDNS](cloudflare-ddns.md)**

    ***

    Dynamic DNS client maintaining authoritative public IP records on Cloudflare.

    [:octicons-arrow-right-24: View Cloudflare DDNS Documentation](cloudflare-ddns.md)

- :simple-tailscale:{ .lg .middle } **[Tailscale Subnet](tailscale-subnet.md)**

    ***

    Tailscale subnet router advertising local LAN routes for remote mesh access.

    [:octicons-arrow-right-24: View Tailscale Subnet Documentation](tailscale-subnet.md)

</div>
