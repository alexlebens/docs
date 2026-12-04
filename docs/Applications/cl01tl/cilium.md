---
title: Cilium
description: >-
    Cilium is a networking, observability, and security solution with an eBPF-based dataplane.
icon: simple/cilium
---

<h1 align="center">Cilium</h1>

<figure markdown="span">
  ![Cilium](/images/logos/cilium.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A networking, observability, and security solution with an eBPF-based dataplane.</figcaption>
</figure>

<div align="center">
  <a href="https://hubble.alexlebens.dev" class="md-button md-button--app">Hubble</a>
</div>

</br>

## Notes

Cilium is the core CNI, network security, and observability engine for the `cl01tl` Talos Kubernetes cluster. Operating at the Linux kernel level with an eBPF-based dataplane, Cilium handles pod connectivity, network policy enforcement, service load balancing, and ingress routing.

### Core Architecture & Capabilities

- **eBPF Dataplane & Native Routing:** Runs in native routing mode (`routingMode: native`, CIDR `10.244.0.0/16`) without overlay encapsulation (no VXLAN/Geneve overhead), with eBPF host routing (`bpf.hostLegacyRouting: false`), eBPF masquerading (`bpf.masquerade: true`), and eBPF TPROXY (`bpf.tproxy: true`) enabled to bypass host netfilter overhead. Node-to-node routes are automatically programmed directly via `autoDirectNodeRoutes`.
- **Complete Kube-Proxy Replacement:** Completely replaces `kube-proxy` with eBPF-based socket load balancing (`socketLB`). Service translation happens at the socket layer (`connect` / `sendmsg` syscalls), eliminating iptables and IPVS connection tracking bottlenecks.
- **BGP Control Plane & UniFi Peering:** Rather than using Layer 2 ARP spoofing, Cilium operates a native BGP control plane that peers directly with the physical network router (**Ubiquiti UniFi Dream Machine Pro**). Worker nodes advertise LoadBalancer VIPs (`10.234.0.30/32` – `10.234.0.39/32`) and PodCIDRs with Equal-Cost Multi-Path (ECMP) routing.
    - Detailed setup, topology, and peering instructions are documented in [Cilium BGP & UniFi Routing](../../Infrastructure/Configuration/bgp-routing.md).
- **Kubernetes Gateway API (Ingress):** Implements the Gateway API (`gateway.networking.k8s.io/v1`) using embedded Envoy proxies. Gateways include `cilium-gateway` (`10.234.0.30`, terminating wildcard TLS for `*.alexlebens.dev`) and `cilium-ssh-gateway` (`10.234.0.35`, proxying SSH traffic to Gitea).
- **Transparent IPsec Encryption:** Encrypts cross-node pod traffic using Linux XFRM IPsec (`rfc4106(gcm(aes))`, 256-bit AES-GCM). The pre-shared key is stored in OpenBao (`/cl01tl/cilium/encryption`), synchronized into `Secret/cilium-ipsec-keys` in `kube-system` via External Secrets Operator, and rotated hitlessly via Cilium's key watcher.
- **Hubble Observability & Dashboards:** Hubble Relay and Hubble UI (`https://hubble.alexlebens.dev`) provide real-time eBPF flow inspection, DNS query tracking, TCP connection metrics, and packet drop analysis, integrated with Prometheus ServiceMonitors and provisioned Grafana dashboards (Cilium Agent, Cilium Operator, Cilium Envoy, and Hubble) in the `networking` folder.

As the central networking fabric of the cluster, Cilium is critical infrastructure—any configuration or version upgrades require special care. The long-term migration plan includes transitioning remaining ingress routes from [Traefik](./traefik/) to Cilium Gateway API.

## Deployed Resources

| Component              | Details                                                                  |
| ---------------------- | ------------------------------------------------------------------------ |
| **Compute (Requests)** | `100m` CPU / `10Mi` Memory                                               |
| **Connectivity**       | HTTPRoute via cilium-gateway (`*.alexlebens.dev, hubble.alexlebens.dev`) |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                        |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.20.5`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/cilium)
- **App Sources:**
    - [github.com/cilium/cilium](https://github.com/cilium/cilium)
    - [github.com/cilium/cilium/tree/main/install/kubernetes/cilium](https://github.com/cilium/cilium/tree/main/install/kubernetes/cilium)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
