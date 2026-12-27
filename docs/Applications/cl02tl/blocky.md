---
title: Blocky
description: >-
    Blocky is a DNS proxy and ad-blocker for the local network written in Go, paired with PowerDNS on cl02tl.
icon: simple/adblock
---

<h1 align="center">Blocky</h1>

<figure markdown="span">
  ![Blocky](/images/logos/blocky.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>HA DNS proxy and ad-blocker paired with ephemeral in-RAM PowerDNS on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

Blocky provides recursive, ad-blocking DNS resolution on `cl02tl` via BGP LoadBalancer IP `10.237.0.32`, forwarding authoritative `alexlebens.dev` queries to a co-located PowerDNS server backed by ephemeral in-RAM SQLite3 (`gsqlite3`).

### Key Features

- **HA Blocky Proxy:** Runs 2 replicas spread across nodes via `topologySpreadConstraints`, serving plain DNS (`53/tcp`, `53/udp`), DNS-over-TLS (`853/tcp`), and DNS-over-HTTPS (`443/tcp`) on BGP LoadBalancer IP `10.237.0.32` with `Certificate/blocky-tls` (`blocky-cl02tl.alexlebens.dev`).
- **Zero-SD-Write PowerDNS:** Uses `powerdns/pdns-auth-51` (`gsqlite3`) stored on a `64Mi` RAM `emptyDir` (`medium: Memory`), seeded on startup by an `initContainer` with the `alexlebens.dev` `NATIVE` zone, `SOA`, and `NS` records. Both `cl01tl` and `cl02tl` `external-dns` instances repopulate records automatically within 5 minutes of any restart.
- **Cross-Cluster API Exposure:** Exposes PowerDNS HTTP API (`8081/tcp`) on BGP LoadBalancer IP `10.237.0.33` so `cl01tl`'s `external-dns` can sync directly without DNS bootstrap loops.
- **Tailscale Exposure:** Annotates `blocky-dns-external` with `tailscale.com/expose: "true"` and `tailscale.com/hostname: blocky-cl02tl` via [Tailscale Operator](./tailscale-operator.md) to expose `cl02tl` Blocky as a secondary DNS endpoint on the tailnet.
- **Hardened Deployment:** Runs non-root (`readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `capabilities.drop: [ALL]`, `RuntimeDefault` seccomp).
- **Observability:** Exposes Prometheus metrics via `ServiceMonitor` for both Blocky (`4000`) and PowerDNS (`8081`), scraped by `alloy` and shipped to `cl01tl`.

## Deployed Resources

| Component              | Details                                                                                                         |
| ---------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Compute (Requests)** | `45m` CPU / `392Mi` Memory (2× Blocky + PowerDNS + initContainer)                                               |
| **Connectivity**       | Blocky LB `10.237.0.32` (`53`, `853`, `443`); Tailscale `blocky-cl02tl`; PowerDNS API LB `10.237.0.33` (`8081`) |
| **TLS Certificate**    | `Certificate/blocky-tls` (`blocky-cl02tl.alexlebens.dev`)                                                       |
| **Secrets**            | `ExternalSecret/powerdns-api-key` (`/cl02tl/powerdns/key`)                                                      |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `v0.39.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/blocky)
- **App Sources:**
    - [github.com/0xERR0R/blocky](https://github.com/0xERR0R/blocky)
    - [github.com/PowerDNS/pdns](https://github.com/PowerDNS/pdns)
    - [github.com/0xERR0R/blocky/pkgs/container/blocky](https://github.com/0xERR0R/blocky/pkgs/container/blocky)
    - [hub.docker.com/r/powerdns/pdns-auth-51](https://hub.docker.com/r/powerdns/pdns-auth-51)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
