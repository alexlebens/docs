---
title: Postfix
description: >-
    Internal SMTP relay forwarding outbound cluster notifications and transactional emails through Gmail SMTP.
icon: simple/gmail
---

<h1 align="center">Postfix</h1>

<figure markdown="span">
  ![Postfix](/images/logos/gmail.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Internal SMTP relay forwarding outbound cluster notifications and transactional emails through Gmail SMTP.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/h36Havfik?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Centralized SMTP relay service used by applications across the cluster to dispatch transactional emails, alerts, and notifications without requiring individual workloads to manage external credentials or direct outbound internet connectivity.

### Key Features

- **Google SMTP Relay:** Relays outbound mail through Google SMTP (`[smtp.gmail.com]:587`) enforced with strict TLS verification (`POSTFIX_smtp_tls_security_level: verify`, `POSTFIX_smtp_tls_mandatory_protocols: >=TLSv1.2`, high ciphers).
- **Cluster Submission Ports:** Exposes internal cluster listeners on port `25` (SMTP) and port `587` (Submission) for authorized client workloads.
- **OpenBao Secrets Sync:** Synchronizes authentication credentials and app passwords securely from OpenBao into `postfix-credentials` via ExternalSecrets.
- **Restricted Network Policy:** Dedicated Kubernetes NetworkPolicy restricts ingress access on ports 25 and 587 strictly to authorized client workloads (including Gitea, Vaultwarden, Immich, Audiobookshelf, Pocket-ID, Dawarich, Outline, Home Assistant, and Postiz).
- **Observability & Health:** Monitored via Prometheus metrics scraping on port 9154 (`ServiceMonitor`) and visualized through a dedicated Grafana Dashboard.

## Deployed Resources

| Component              | Details                           |
| ---------------------- | --------------------------------- |
| **Compute (Requests)** | `10m` CPU / `52Mi` Memory         |
| **Observability**      | ServiceMonitor, Grafana Dashboard |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `5.2.1-alpine`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/postfix)
- **App Sources:**
    - [github.com/bokysan/docker-postfix](https://github.com/bokysan/docker-postfix)
    - [hub.docker.com/r/boky/postfix/](https://hub.docker.com/r/boky/postfix/)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
