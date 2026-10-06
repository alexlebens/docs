---
title: Frigate
description: >-
    NVR with realtime local object detection for IP cameras.
icon: simple/frigate
---

<h1 align="center">Frigate</h1>

<figure markdown="span">
  ![Frigate](/images/logos/frigate.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Frigate](/images/logos/frigate-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>NVR with realtime local object detection for IP cameras.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/bfppwi6gttv5sd?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://frigate.alexlebens.dev" class="md-button md-button--app">Frigate</a>
</div>

</br>

## Notes

Frigate serves as the homelab's real-time Network Video Recorder (NVR), handling IP camera video ingestion, hardware-accelerated video decoding, on-device AI object and audio detection, GenAI-assisted event review, and continuous recording storage.

### Key Architecture & Workloads

- **Video Ingestion & Hardware Acceleration**: Streams are ingested via RTSP and WebRTC through `go2rtc` with Intel QuickSync / VAAPI GPU hardware acceleration (`intel/i915`) passed through to the container for efficient H.264/H.265 decoding.
- **AI Object & Audio Detection**: Utilizes OpenVINO detectors (`ssdlite_mobilenet_v2`) for local real-time object recognition (people, cars, animals) alongside dedicated audio detection filters (speech, screaming, barking).
- **GenAI & Semantic Search**: Integrates with the homelab's Ollama cluster (`ollama-router.ollama`) using `gemma4:e4b` for automated event descriptions and `jinav1` for semantic video search and natural language tracking.
- **Storage & Retention**: Application configuration and SQLite metadata reside on a 5Gi `ceph-block` PVC mounted at `/config`, while continuous 24/7 video recordings, detection clips, and snapshot archives are stored on a 500Gi iSCSI volume (`frigate-media`) backed by Synology storage. Retention is managed automatically (7-day continuous, 30-day alerts/detections/snapshots) with active disk cleanup safeguards.
- **Authentication & Security**: Protected by an `oauth2-proxy` sidecar authenticated via [Pocket ID](./pocket-id-operator/) (OIDC SSO), restricting access to members of the `admin` group.
- **Alerting & Push Notifications**: Dispatches real-time webhook push alerts with interactive deep links to the internal [ntfy](./ntfy.md) server (`ntfy.ntfy:80`), with Prometheus monitoring camera FPS and uptime via `ServiceMonitor` and Alertmanager.
- **Multi-Tier State Protection**: Configuration and SQLite database state (`/config`) are backed up via [VolSync](./volsync.md) replicating across Tier A (daily local), Tier C (weekly NAS), and Tier D (weekly Backblaze B2).

## Deployed Resources

| Component              | Details                                                                 |
| ---------------------- | ----------------------------------------------------------------------- |
| **Compute (Requests)** | `100m` CPU / `2Gi` Memory                                               |
| **GPU / Acceleration** | intel/i915: 1                                                           |
| **Storage Requested**  | 505Gi Total &mdash; `5Gi` (ceph-block), `500Gi` (synology-iscsi-delete) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`frigate.alexlebens.dev`)                |
| **Authentication**     | Pocket ID (OIDC SSO), OAuth2 Proxy                                      |
| **Notifications**      | ntfy push webhook (`http://ntfy.ntfy:80`)                               |
| **Observability**      | Blackbox Probe, ServiceMonitor, Grafana Dashboard                       |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `30 8 * * *`  |
| VolSync Backups | `35 10 * * 5` |
| VolSync Backups | `35 9 * * 5`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `0.18.0`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/frigate)
- **App Sources:**
    - [frigate.video/](https://frigate.video/)
    - [github.com/blakeblackshear/frigate](https://github.com/blakeblackshear/frigate)
    - [github.com/oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
    - [github.com/blakeblackshear/frigate/pkgs/container/frigate](https://github.com/blakeblackshear/frigate/pkgs/container/frigate)
    - [quay.io/repository/oauth2-proxy/oauth2-proxy](https://quay.io/repository/oauth2-proxy/oauth2-proxy)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
