---
title: Generic Device Plugin
description: >-
    Generic Device Plugin advertises USB HID and ALSA capture devices as Kubernetes extended resources on cl02tl without requiring privileged workload pods.
icon: material/usb-port
---

<h1 align="center">Generic Device Plugin</h1>

<figure markdown="span">
  ![Generic Device Plugin](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Exposes USB HID and ALSA audio capture devices as <code>devic.es/*</code> extended resources on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

`generic-device-plugin` runs as a `system-node-critical` DaemonSet across `cl02tl` nodes (including control-plane nodes) to discover attached USB and ALSA character devices and advertise them to the kubelet as allocatable extended resources under the `devic.es` domain.

### Key Features

- **USB Device Matching (`devic.es/eaton-ups`):** Uses native USB discovery (`vendor: "0463"`, `product: "ffff"`) to expose the Eaton 5PX 1500RT G2 UPS bus node (`/dev/bus/usb/<bus>/<dev>`) to non-privileged `nut-server` pods.
- **ALSA Capture Matching (`devic.es/capture`):** Explicitly pairs `/dev/snd/controlC{0..3}` with `/dev/snd/pcmC{0..3}D0c` at native paths so ALSA `plughw:CARD=A28,DEV=0` works inside `mediamtx` while ignoring playback-only HDMI devices.
- **Privileged Namespace Constraints:** Runs in a `privileged` Pod Security Standard namespace with `hostPath` mounts for `/var/lib/kubelet/device-plugins` and read-only `/dev`, and runs as UID `0` solely to create kubelet device-plugin Unix sockets. Root filesystem is read-only with `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp, and all Linux capabilities dropped.
- **Observability:** Exposes Prometheus metrics and health checks on `:8080` (`/metrics`, `/health`), scraped every `1m` by a `ServiceMonitor` picked up by `cl02tl` [Alloy](./alloy.md) and remote-written to Thanos with `cluster="cl02tl"`.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `5m` CPU / `20Mi` Memory |
| **Observability**      | ServiceMonitor           |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.3.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/generic-device-plugin)
- **App Sources:**
    - [github.com/squat/generic-device-plugin](https://github.com/squat/generic-device-plugin)
    - [github.com/squat/generic-device-plugin/pkgs/container/generic-device-plugin](https://github.com/squat/generic-device-plugin/pkgs/container/generic-device-plugin)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
