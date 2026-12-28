---
title: Blackbox Exporter
description: >-
    Network endpoint, HTTP/S service, TCP daemon, and SSL certificate probing across local and remote homelab infrastructure.
icon: simple/prometheus
---

<h1 align="center">Blackbox Exporter</h1>

<figure markdown="span">
  ![Blackbox Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Probing network endpoints, HTTP/S services, TCP daemons, and SSL certificate expiration across local and remote infrastructure.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/ffoye7lvie8e8a?orgId=1" class="md-button md-button--grafana">Blackbox Dashboard</a>
</div>

</br>

## Notes

The [Prometheus Blackbox Exporter](https://github.com/prometheus/blackbox_exporter) performs blackbox probing of network endpoints over HTTP, HTTPS, DNS, TCP, and ICMP. It provides vital uptime visibility, latency monitoring, and SSL certificate expiration tracking across the entire homelab.

### Dual In-Cluster Exporter Architecture

The deployment runs two dedicated Blackbox Exporter instances (each deployed with 2 replicas for high availability):

1. **`blackbox` (Internal Prober):** Resolves addresses using cluster CoreDNS. Used for probing cluster services, local Raspberry Pi daemons, network hardware, and IoT devices.
2. **`blackbox-cloudflare` (External Edge Prober):** Configured with `dnsPolicy: None` and external nameservers (`1.1.1.1`, `1.0.0.1`). This forces probes through the public Cloudflare edge network, avoiding internal split-horizon DNS overrides to accurately test external availability.

### Distributed Multi-Site Probers

To ensure probes are not impacted by a single vantage point, probing targets are evaluated across distributed nodes:

- **Local Cluster Nodes (`cl01tl`):** In-cluster probing via `blackbox.blackbox.svc.cluster.local:9115` (also exposed on BGP LoadBalancer `10.234.0.36:9115` / `blackbox-cl01tl.alexlebens.dev` for cross-cluster probing from `cl02tl`). Monitors `cl02tl` services cross-cluster alongside `cl02tl`'s own prober.
- **`cl02tl` Cluster Prober:** Out-of-band probing via `blackbox-cl02tl.alexlebens.dev:9115`. Monitors `cl01tl` nodes/APIs, `cl02tl` services, `ps02sn`, and IoT devices.
- **Remote Site Node:** Remote probing routed to [ps10rp](../../Hardware/Raspberry%20Pi/ps10rp.md) over Tailscale MagicDNS (`blackbox-exporter-ps10rp.boreal-beaufort.ts.net:9115`).

### Probed Target Categories

Probes are declared as Prometheus Operator `Probe` CRDs organized by functional groups:

- **Hardware:** UniFi network controller, PiKVM (`dv02kv`), Synology NAS web interfaces (`synology`, `synology-bond`, `ps02sn-bond`), and HDHomeRun TV tuners (`hdhr`, `dv01hr`).
- **IoT & Sensors:** AirGradient air quality monitors (`it01ag`), Philips Hue Bridge (`it02ph`), and smart plugs/switches.
- **Host Daemons:** Node Exporters, UPS Exporters, Garage S3/health, and Grafana Alloy agents across bare-metal Raspberry Pi and Synology NAS (`ps02sn`) nodes.
- **Cluster Control Plane:** Talos Kubernetes API endpoints (`cl01tl:6443`, VIP `cl01tl-api:6443`) and worker node Kubelet health endpoints (`:10250/healthz`).
- **TCP & TLS Services:** Blocky DNS (`:53`), NUT UPS server (`:3493`), MediaMTX RTSP video streaming (`:8554`), Garage RPC (`:3901`), Talos API (`:50000`), and Chrony NTS TLS (`:4460`).
- **Remote Home Services:** Offsite services reached via `ps10rp` including Gitea, Garage UI, Home Web, 3D printer, and remote Blocky DNS.

### Secret Management & Alerting

- **Configuration:** Module definitions (`blackbox.yaml`) are rendered declaratively by the `ExternalSecret/blackbox-exporter-config` v2 template in the Helm chart, injecting only Pocket ID OAuth2 client credentials (`clientId`, `clientSecret`) from OpenBao (`/cl01tl/pocket-id/oidc/blackbox`).
- **OAuth2 Probing (`http_2xx_oauth2`):** Registers a confidential `PocketIDOIDCClient` (`blackbox`) granted `client_credentials` access to the `oauth2-proxy` `PocketIDAPI` (`https://oauth2-proxy.alexlebens.dev`), allowing Blackbox Exporter to retrieve short-lived JWTs from Pocket ID when probing `oauth2-proxy`-protected services configured with `OAUTH2_PROXY_SKIP_JWT_BEARER_TOKENS=true`.
- **Automated Alerts (`PrometheusRule`):**
    - **`EndpointDown`:** Triggers with `critical` severity if an endpoint probe fails for more than 30 seconds (`probe_success == 0`).
    - **`EndpointHighLatency`:** Triggers with `warning` severity if response latency exceeds 5 seconds for more than 2 minutes.
    - **`SSLCertificateExpiringSoon`:** Triggers with `warning` severity if an SSL/TLS certificate expires in less than 7 days.

---

## Deployed Resources

| Component              | Details                                           |
| ---------------------- | ------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `60Mi` Memory                         |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.30.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/blackbox)
- **App Sources:**
    - [github.com/prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter)
    - [quay.io/repository/prometheus/blackbox-exporter](https://quay.io/repository/prometheus/blackbox-exporter)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-blackbox-exporter](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-blackbox-exporter)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
