---
title: Kubelet Serving Certificate Approver
description: >-
    Kubelet Serving Certificate Approver is a custom approving controller which approves kubernetes.io/kubelet-serving Certificate Signing Request that kubelet use to serve TLS endpoints.
icon: simple/kubernetes
---

<h1 align="center">Kubelet Serving Certificate Approver</h1>

<figure markdown="span">
  ![Kubelet Serving Certificate Approver](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A custom approving controller which approves kubernetes.io/kubelet-serving Certificate Signing Request that kubelet use to serve TLS endpoints.</figcaption>
</figure>

</br>

## Notes

Kubelet Serving Certificate Approver is a dedicated controller that automatically inspects and approves `kubernetes.io/kubelet-serving` Certificate Signing Requests (CSRs) issued by `cl02tl` kubelets.

In Talos Linux and standard Kubernetes clusters where kubelets run with `serverTLSBootstrap: true`, each kubelet requests a serving certificate on startup and upon certificate expiration. Because the built-in Kubernetes CSR approver deliberately leaves serving CSRs unapproved for security reasons, an automated approving controller is required. This controller validates that requested Subject Alternative Names (SANs) match the node's registered IP addresses and hostnames before approving the CSR, allowing cluster components such as [Metrics Server](metrics-server.md) and [Alloy](alloy.md) to securely scrape kubelet metrics over HTTPS without insecure TLS bypass flags once CSR approval is verified.

### Key Features

- **Automated CSR Approval:** Intercepts and approves `kubernetes.io/kubelet-serving` CSRs automatically for authorized `cl02tl` nodes.
- **Node SAN Validation:** Verifies requested IP addresses and DNS names against the node resource in the Kubernetes API to prevent impersonation.
- **Secure Metrics Scraping:** Enables end-to-end TLS verification for Metrics Server and Alloy cAdvisor scraping on `cl02tl`.
- **Observability & Health:** Exposes controller metrics on `:9090` via a `ServiceMonitor` (scraped by [Alloy](alloy.md)) and health probes on `:8080/healthz` monitored via `cl02tl`'s [Blackbox](blackbox.md) prober.

## Deployed Resources

| Component              | Details                        |
| ---------------------- | ------------------------------ |
| **Compute (Requests)** | `1m` CPU / `20Mi` Memory       |
| **Observability**      | Blackbox Probe, ServiceMonitor |

## Schedules & Backups

*No automated backup schedules configured for this application.*

*View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages.*

## Sources

- **Version:** `0.12.1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/kubelet-serving-cert-approver)
- **App Sources:**
    - [github.com/alex1989hu/kubelet-serving-cert-approver](https://github.com/alex1989hu/kubelet-serving-cert-approver)
    - [github.com/alex1989hu/kubelet-serving-cert-approver/pkgs/container/kubelet-serving-cert-approver](https://github.com/alex1989hu/kubelet-serving-cert-approver/pkgs/container/kubelet-serving-cert-approver)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
