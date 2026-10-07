---
title: Garage Cluster A
description: >-
    Primary on-premise bulk S3 object storage running natively on Synology DSM (ps02sn) with cluster telemetry, monitoring, and web UI.
icon: material/server-network
---

<h1 align="center">Garage Cluster A</h1>

<figure markdown="span">
  ![Garage](/images/logos/garage.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Primary on-premise bulk S3 object storage running natively on Synology DSM (ps02sn) with cluster telemetry, monitoring, and web UI.</figcaption>
</figure>

<div align="center">
</div>

</br>

## Notes

Provides the Kubernetes-side management UI, Single Sign-On, and Prometheus telemetry configuration for the primary **Tier A (`a_ps02sn`)** bulk S3 object storage cluster running natively on Synology DSM (`ps02sn` / `10.232.1.61`).

The storage daemon itself runs natively on the NAS via Docker Compose (documented in [ps02sn Garage](../ps02sn/garage.md)) backed by Synology SHR-1 Btrfs disk pools on the [Synology RS2418RP+](../../Hardware/synology-nas.md). This Helm chart (`garage-a`) deploys the user interface, OIDC authentication bridge, and Prometheus Operator scraping pipeline into `cl01tl`.

Used for high-capacity continuous streaming, heavy disk I/O, database archives (PostgreSQL, MariaDB), Loki logging, Thanos long-term metrics storage, and VolSync cluster backups provisioned via the `s3-bucket` and [garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket) charts.

### Architecture & Endpoints

- **S3 API Endpoint**: `http://synology.alexlebens.dev:3900` (`http://10.232.1.61:3900`)
- **Admin & Telemetry Endpoint**: `http://synology.alexlebens.dev:3903` (`http://10.232.1.61:3903`)
- **Web Interface**: `https://a-ui.s3.alexlebens.dev` authenticated via [Pocket ID](./pocket-id-operator.md) OIDC Single Sign-On (`AlexAuth`).
- **Telemetry Scraping**: Monitored via Prometheus Operator `ScrapeConfig` targeting `ps02sn.alexlebens.dev:3903` with administrative bearer tokens synchronized from OpenBao under `/ps02sn/garage/token`.

### OpenBao Secrets Integration

The `garage-a` deployment synchronizes required credentials and tokens dynamically through External Secrets Operator:

| Secret Name in K8s     | OpenBao Path                      | Key Attributes                              | Purpose                                                                           |
| ---------------------- | --------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------- |
| `garage-token`         | `/ps02sn/garage/token`            | `admin-token`, `metric-token`, `rpc-secret` | Authorizes `garage-ui` and Prometheus ScrapeConfig against the Synology admin API |
| `garage-a-oidc-secret` | `/cl01tl/pocket-id/oidc/garage-a` | `clientSecret`, `clientID`                  | Auto-provisioned by `pocket-id-client` subchart for OIDC SSO authentication       |
| `garage-ui-jwt-key`    | `/cl01tl/garage-a/jwt`            | `jwt-key.pem`                               | Session token signing for the web UI                                              |

### Application Provisioning

Applications in Kubernetes target Tier A by setting `target: a` or `target: a_ps02sn` in their `s3-bucket` values. OpenTofu automatically creates the bucket, provisions access keys on the Synology node, and writes credentials to `/ps02sn/garage/keys/<bucket>`, which are then mounted into application pods as `<app>-secret`.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `128Mi` Memory                              |
| **Connectivity**       | HTTPRoute via traefik-gateway (`a-ui.s3.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO `AlexAuth`, platform-admin group)    |
| **Observability**      | Blackbox Probe, Prometheus Operator ScrapeConfig         |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.13.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/garage-a)
- **App Sources:**
    - [git.deuxfleurs.fr/Deuxfleurs/garage](https://git.deuxfleurs.fr/Deuxfleurs/garage)
    - [github.com/Noooste/garage-ui](https://github.com/Noooste/garage-ui)
    - [hub.docker.com/r/noooste/garage-ui](https://hub.docker.com/r/noooste/garage-ui)
    - [github.com/Noooste/garage-ui/tree/main/helm/garage-ui](https://github.com/Noooste/garage-ui/tree/main/helm/garage-ui)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
