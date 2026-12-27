---
title: MediaMTX
description: >-
    Low-latency RTSP media streamer with hardware ALSA audio capture on cl02tl, automatically scheduled on the node with a USB microphone attached.
icon: material/multimedia
---

<h1 align="center">MediaMTX</h1>

<figure markdown="span">
  ![MediaMTX](/images/logos/mediamtx.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Streams denoised ALSA microphone audio over RTSP on <code>cl02tl</code>.</figcaption>
</figure>

</br>

## Notes

`mediamtx` runs `bluenviron/mediamtx` (`1.23.0-ffmpeg`) on `cl02tl` to replace the standalone Compose service on [`ps09rp`](../ps09rp/mediamtx.md). It stays `Pending` until a `cl02tl` node has a USB audio capture device attached, at which point Kubernetes schedules it automatically.

### Key Features

- **Hardware-Gated Scheduling:** Requires both the [Node Feature Discovery](./node-feature-discovery.md) label `usb.feature.node.kubernetes.io/audio: "true"` and the [Generic Device Plugin](./generic-device-plugin.md) extended resource `devic.es/capture: "1"` (requests and limits). Uses the `Recreate` deployment strategy to prevent single-device rollouts from deadlocking.
- **Audio Pipeline:** Runs FFmpeg via `MTX_PATHS_MIC_RUNONINIT` (with `MTX_PATHS_MIC_RUNONINITRESTART=yes`), capturing `plughw:CARD=A28,DEV=0`, applying RNNoise speech denoising (`/tmp/lq.rnnn` cached in an `emptyDir` mount at `/tmp`) and normalization filters, encoding AAC, and publishing `rtsp://127.0.0.1:8554/mic`.
- **Networking:** Exposed on Cilium BGP LoadBalancer IP `10.237.0.36` (`8554/tcp`, `8554/udp`) with `external-dns` records (`mediamtx.alexlebens.dev`, `mediamtx-cl02tl.alexlebens.dev`).
- **Security Constraints:** Runs with `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp, and all Linux capabilities dropped. Runs as UID `0` solely because Talos `devtmpfs` creates `/dev/snd/*` owned by `root:root`.
- **Observability:** Enables built-in Prometheus metrics (`MTX_METRICS=yes`) on `:9998`, scraped every `30s` by a `ServiceMonitor` picked up by `cl02tl` [Alloy](./alloy.md) and remote-written to Thanos with `cluster="cl02tl"`.

## Deployed Resources

| Component              | Details                                             |
| ---------------------- | --------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `128Mi` Memory / `1` `devic.es/capture` |
| **Network**            | LoadBalancer `10.237.0.36:8554` (TCP/UDP)           |
| **Observability**      | ServiceMonitor (`:9998`)                            |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `1.23.0-ffmpeg`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl02tl/helm/mediamtx)
- **App Sources:**
    - [github.com/bluenviron/mediamtx](https://github.com/bluenviron/mediamtx)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
