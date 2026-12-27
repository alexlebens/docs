---
title: NUT Server
description: >-
    Network UPS Tools (NUT) server and Prometheus exporter on cl02tl, automatically scheduled on the node with the Eaton 5PX 1500RT G2 USB UPS attached.
icon: material/transit-connection-variant
---

<h1 align="center">NUT Server</h1>

<figure markdown="span">
  ![Eaton UPS](/images/devices/eaton-5PX1500RTG2.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Monitors the Eaton 5PX 1500RT G2 UPS over USB HID and serves telemetry on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

`nut-server` runs `instantlinux/nut-upsd` alongside `ghcr.io/druggeri/nut_exporter` on `cl02tl` to replace the standalone Compose stack on [`ps08rp`](../ps08rp/nut-server.md). It stays `Pending` until a `cl02tl` node presents the Eaton UPS USB device (`0463:ffff`), at which point Kubernetes schedules it automatically.

For architectural details and the staged shutdown sequence, refer to the [Eaton UPS Hardware Guide](../../Hardware/eaton-ups.md).

### Key Features

- **Hardware-Gated Scheduling:** Requires both the [Node Feature Discovery](./node-feature-discovery.md) label `eaton.feature.node.kubernetes.io/ups: "true"` and the [Generic Device Plugin](./generic-device-plugin.md) extended resource `devic.es/eaton-ups: "1"` (requests and limits). Uses the `Recreate` deployment strategy to prevent single-device rollouts from deadlocking.
- **Networking & Exposure:** Exposed on Cilium BGP LoadBalancer IP `10.237.0.35:3493/tcp` with `external-dns` records (`nut.alexlebens.dev`, `nut-cl02tl.alexlebens.dev`) and Tailscale exposure (`nut-cl02tl`).
- **Secrets Management:** `upsd.users` (`admin`, `upsclient`, `monuser`) is rendered via `ExternalSecret/nut-server-users` from OpenBao key `/cl02tl/nut-server/users` (`admin_password`, `upsclient_password`, `monuser_password`) and mounted at `/etc/nut/local/upsd.users`. Non-sensitive configs (`nut.conf`, `ups.conf`, `upsd.conf`) are mounted from `ConfigMap/nut-server` via `subPath`.
- **Security Constraints:** Both containers enforce `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, and `RuntimeDefault` seccomp. `nut-exporter` runs non-root (`65532:65532`) with all capabilities dropped; `nut-upsd` starts as UID `0` with minimal capabilities (`CHOWN`, `DAC_OVERRIDE`, `FOWNER`, `SETGID`, `SETUID`) to access the injected `/dev/bus/usb` HID node and initialize `/etc/nut` and `/var/run/nut` before dropping to user `nut`.
- **Observability:** Exposes `nut_exporter` on `:9199/ups_metrics?ups=ups`, scraped every `30s` by a `ServiceMonitor` relabeled with `job="nut-exporter"` (matching the `Eaton UPS` Grafana dashboard) and remote-written to Thanos by `cl02tl` [Alloy](./alloy.md).

## Deployed Resources

| Component              | Details                                               |
| ---------------------- | ----------------------------------------------------- |
| **Compute (Requests)** | `15m` CPU / `52Mi` Memory / `1` `devic.es/eaton-ups` |
| **Network**            | LoadBalancer `10.237.0.35:3493/tcp`, Tailscale        |
| **Secrets**            | ExternalSecret (`nut-server-users`)                   |
| **Observability**      | ServiceMonitor (`job="nut-exporter"`)                 |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `2.8.5-r1`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/nut-server)
- **App Sources:**
    - [github.com/networkupstools/nut](https://github.com/networkupstools/nut)
    - [github.com/instantlinux/docker-tools/tree/main/images/nut-upsd](https://github.com/instantlinux/docker-tools/tree/main/images/nut-upsd)
    - [github.com/DRuggeri/nut_exporter](https://github.com/DRuggeri/nut_exporter)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
