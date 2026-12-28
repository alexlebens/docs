---
title: USB Device Passthrough (cl02tl)
description: Hardware-gated USB HID and ALSA audio passthrough on cl02tl using Talos extensions, Node Feature Discovery, and Generic Device Plugin without privileged workload pods
icon: material/usb-port
---

<h1 align="center">USB Device Passthrough on cl02tl</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Non-privileged, hardware-gated USB scheduling on <code>cl02tl</code> combining Talos extensions, Node Feature Discovery (NFD), and Generic Device Plugin.</figcaption>
</figure>

</br>

## Overview & Topology

Hardware-bound workloads on `cl02tl` never hardcode node names or run with `privileged: true`. Instead, each workload pairs a **Node Feature Discovery (NFD)** `nodeSelector` with a **Generic Device Plugin** `devic.es/*` extended resource claim. If no node has the USB device attached, the pod stays `Pending`; as soon as the device is plugged in (or a worker node joins with it attached), Kubernetes schedules the pod automatically.

```mermaid
flowchart LR
    subgraph Node["Talos Linux Node (arm64)"]
        USB["USB Device<br/>(HID / ALSA)"] --> Ext["Kernel Module<br/>(snd-usb-audio)"]
        Ext --> NFD["NFD Worker<br/>Custom Label Rule"]
        Ext --> GDP["Generic Device Plugin<br/>(devic.es/*)"]
    end
    NFD --> Sched["Kubernetes Scheduler<br/>(nodeSelector + Extended Resource)"]
    GDP --> Sched
    Sched --> Pod["Workload Pod<br/>(strategy: Recreate, no privileged: true)"]
```

---

## Reference Matrix

| Workload                                                | Node (Current)                  | USB Device                              | NFD Label (`nodeSelector`)                     | Extended Resource (`devic.es/*`) | Kernel / Schematic Requirement                   |
| :------------------------------------------------------ | :------------------------------ | :-------------------------------------- | :--------------------------------------------- | :------------------------------- | :----------------------------------------------- |
| [`nut-server`](../../Applications/cl02tl/nut-server.md) | `talos-3tr-xue` (`10.238.0.22`) | Eaton 5PX 1500RT G2 UPS (`0463:ffff`)   | `eaton.feature.node.kubernetes.io/ups: "true"` | `devic.es/eaton-ups: "1"`        | Built-in USB HID (`usbhid`)                      |
| [`mediamtx`](../../Applications/cl02tl/mediamtx.md)     | `talos-itp-e01` (`10.238.0.21`) | USB Microphone (`A28`, ALSA `/dev/snd`) | `usb.feature.node.kubernetes.io/audio: "true"` | `devic.es/capture: "1"`          | `siderolabs/usb-audio-drivers` + `snd-usb-audio` |

---

## Implementation & Lessons Learned

### 1. Stock Talos ARM64 Omits USB Audio Kernel Modules

Stock Talos `v1.14.8` (`6.18.67-talos`) does not ship `/lib/modules/6.18.67-talos/kernel/sound`. To expose ALSA devices under `/dev/snd`:

- Add `siderolabs/usb-audio-drivers` to `infrastructure/hosts/ps02sn/pxe/schematics/arm64.yaml` (Image Factory schematic `8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889`).
- Load `snd-usb-audio` in `infrastructure/clusters/cl02tl/talos/patches/common.yaml` under `machine.kernel.modules`.

### 2. Hardware-Gated Auto-Scheduling (`NFD` + `generic-device-plugin`)

- **[Node Feature Discovery](../../Applications/cl02tl/node-feature-discovery.md)** watches USB device classes (`01`, `02`, `03`, `0e`, `ef`, `fe`, `ff`) and applies custom labels (`eaton.feature.node.kubernetes.io/ups` for `0463:ffff`, `usb.feature.node.kubernetes.io/audio` for USB class `01`).
- **[Generic Device Plugin](../../Applications/cl02tl/generic-device-plugin.md)** exposes `/dev/bus/usb` devices via native `vendor`/`product` matching (`devic.es/eaton-ups`) and pairs `/dev/snd/controlC{0..3}` + `/dev/snd/pcmC{0..3}D0c` at native paths (`devic.es/capture`).
- Pods request **and** limit the extended resource (`"1"`), so they remain safely `Pending` until a matching node becomes available and automatically reschedule if the USB device is moved to another `cl02tl` node.

> [!IMPORTANT]
> **Always use `strategy: Recreate` on single-device Deployments.** Kubernetes defaults to `RollingUpdate` (`maxSurge: 25%`), which deadlocks trying to schedule the replacement pod while the old pod still holds the sole `devic.es/*` device.

### 3. Container Security Constraints

- **ALSA `/dev/snd/*` ownership (`mediamtx`):** Talos `devtmpfs` creates `/dev/snd/*` owned by `root:root`. The container runs as UID `0` to open the injected device nodes without `privileged: true`, while keeping `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `RuntimeDefault` seccomp, and `capabilities.drop: ["ALL"]`.
- **`instantlinux/nut-upsd` under `readOnlyRootFilesystem: true`:**
    - Mount `emptyDir` volumes at **`/run`**, `/var/run/nut`, `/etc/nut`, and `/tmp`. On Alpine, `/var/run` is a symlink to `/run`; without `/run`, the entrypoint fails with `can't create /var/run/upsmon.pid: Read-only file system`.
    - Run with minimal capabilities (`CHOWN`, `DAC_OVERRIDE`, `FOWNER`, `SETGID`, `SETUID`) for the entrypoint to initialize `/etc/nut` and `/var/run/nut` before dropping to user `nut`.
    - Keep `upsd.users` out of ConfigMaps (Trivy `KSV-0109`) by rendering it from OpenBao (`secret/cl02tl/nut-server/users`) via `ExternalSecret/nut-server-users` and mounting via `subPath`.
    - **Also inject `API_PASSWORD` from the same `ExternalSecret` into `containers.main.env`**. `instantlinux/nut-upsd`'s entrypoint generates `upsmon.conf` from `API_USER` + `API_PASSWORD`; if `API_PASSWORD` is unset, `upsmon` exits with `Unable to use old-style MONITOR line without a username`.

> [!NOTE]
> **Future Migration:** Revisit Kubernetes Dynamic Resource Allocation (`DRA`, `resource.k8s.io/v1`) once USB DRA drivers mature, potentially replacing `generic-device-plugin`.
