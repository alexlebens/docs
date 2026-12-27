---
title: Blackbox Exporter
description: >-
    Network endpoint, HTTP/S service, TCP daemon, and SSL certificate probing from cl02tl.
icon: simple/prometheus
---

<h1 align="center">Blackbox Exporter</h1>

<figure markdown="span">
  ![Blackbox Exporter](/images/logos/prometheus.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Out-of-band probing of network endpoints, HTTP/S services, TCP daemons, and SSL certificates from <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

The [Prometheus Blackbox Exporter](https://github.com/prometheus/blackbox_exporter) runs as a stateless 2-replica prober on `cl02tl` for out-of-band probing of `cl01tl` and local homelab endpoints.

### Key Features

- **External BGP Exposure:** Exposed on BGP LoadBalancer IP `10.237.0.34:9115` (`blackbox-cl02tl.alexlebens.dev`) for cross-cluster probing.
- **Declarative Config with OpenBao Credentials:** Renders `blackbox.yaml` declaratively via `ExternalSecret/blackbox-exporter-config` (v2 template), pulling Pocket ID OAuth2 `client_credentials` (`clientId`, `clientSecret`) from OpenBao (`/cl01tl/pocket-id/oidc/blackbox`) for the `http_2xx_oauth2` module, with `reloader.stakater.com/auto: "true"` for automatic reload on config updates.
- **Hardened Deployment:** Runs non-root (`1000:1000`) with `RuntimeDefault` seccomp profile and zero local state.
- **Observability:** Exposes self-metrics via `ServiceMonitor`, scraped by `alloy` and shipped to `cl01tl`.

## Deployed Resources

| Component              | Details                                                                |
| ---------------------- | ---------------------------------------------------------------------- |
| **Compute (Requests)** | `10m` CPU / `60Mi` Memory (2 replicas × `5m` / `30Mi`)                 |
| **Connectivity**       | BGP LoadBalancer `10.237.0.34:9115` (`blackbox-cl02tl.alexlebens.dev`) |
| **Secrets**            | `ExternalSecret/blackbox-exporter-config` (`/cl02tl/blackbox/config`)  |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.30.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/blackbox)
- **App Sources:**
    - [github.com/prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter)
    - [quay.io/repository/prometheus/blackbox-exporter](https://quay.io/repository/prometheus/blackbox-exporter)
    - [github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-blackbox-exporter](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus-blackbox-exporter)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
