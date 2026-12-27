---
title: Eaton UPS
description: Uninterruptible Power Supply
icon: material/power-plug-battery-outline
---

<h1 align="center">Eaton 5PX1500RTG2</h1>

<figure markdown="span">
  ![Eaton 5PX1500RTG2](/images/devices/eaton-5PX1500RTG2.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An uninterruptible power supply is a battery backup to endure power outages and allow for graceful shutdown of hardware.</figcaption>
</figure>

</br>

## Overview & Architecture

The Eaton 5PX1500RTG2 powers the rack via two 1U power strips. The input is monitored by the [Shelly plug](./IoT/shelly-plus-plug). Estimated runtime under typical load is approximately 15 minutes.

To protect data storage systems from filesystem corruption during a power outage, a centralized [Network UPS Tools (NUT)](https://networkupstools.org/) server is deployed as [`nut-server`](../Applications/cl02tl/nut-server.md) on `cl02tl` (automatically scheduled on worker [`talos-3tr-xue`](./Raspberry%20Pi/ps08rp.md), formerly standalone host `ps08rp`).

```
+-----------------------------------------------------------------------------------+
|                            Eaton 5PX1500RTG2 UPS                                  |
|                            (1440W / ~15 min runtime)                              |
+-----------------------------------------+-----------------------------------------+
                                          | USB HID (/dev/bus/usb via devic.es/eaton-ups)
                                          v
+-----------------------------------------------------------------------------------+
|              NUT Master Server (cl02tl / nut-server - 10.237.0.35)                |
|              - nut.alexlebens.dev:3493 (upsd)                                     |
|              - nut-exporter ServiceMonitor (port 9199)                            |
|              - Tailscale node (nut-cl02tl)                                        |
+-------------------------+-------------------------+-------------------------------+
                          |                         |                               |
             upsmon (port 3493)        upsmon (port 3493)              upsmon (port 3493)
                          |                         |                               |
                          v                         v                               v
                   +--------------+          +--------------+               +--------------+
                   | Talos NUCs   |          | Talos Pis    |               | Synology NAS |
                   | (cl01tl)     |          | (cl02tl)     |               | (95TB SHR-1) |
                   | Tier 1 (5m)  |          | Tier 1 (5m)  |               | Tier 2 (8m)  |
                   +--------------+          +--------------+               +--------------+
```

## Staged Shutdown Sequence

Orderly shutdown is critical to avoid data corruption: workloads and distributed storage consumers (Talos nodes writing to Ceph and NFS) must stop and flush writes **before** the primary storage provider (Synology NAS) unmounts its storage pools.

1. **Phase 1: Grace Period (0–4 minutes on battery)**:
    - Brief power blips are absorbed by the battery without triggering service shutdowns.
2. **Phase 2: Compute & Workloads (~5 minutes on battery or < 50% capacity)**:
    - Talos nodes (`cl01tl`) running the `siderolabs/nut-client` extension receive notification and execute `/sbin/poweroff`.
    - Pods are drained, Rook Ceph OSD writes are flushed to SSDs, and NFS mounts are cleanly disconnected.
3. **Phase 3: Shared Storage (~8 minutes on battery or < 30% capacity)**:
    - The [Synology NAS](./synology-nas.md) receives the secondary signal from `10.237.0.35:3493` via DSM's native UPS client.
    - DSM stops storage packages and unmounts the 95TB SHR-1 volume pool, entering Safe Mode with disks spun down.
4. **Phase 4: UPS Standby & Cutoff (< 15% capacity)**:
    - `nut-server` issues the final shutdown signal to the Eaton 5PX, instructing it to cut outlet power after a grace delay.
5. **Phase 5: Power Restoration**:
    - Mains power returns. The Eaton 5PX restarts its inverter and energizes the outlets.
    - Connected servers automatically power on via BIOS "Restore on AC Power Loss" settings.

## Service Configuration

### NUT Server (`cl02tl`)

- **Chart Location**: `infrastructure/clusters/cl02tl/helm/nut-server`
- **Endpoint**: `nut.alexlebens.dev:3493` (`10.237.0.35`), Tailscale node `nut-cl02tl`
- **Containers**:
    - `main` (`instantlinux/nut-upsd`): Runs `usbhid-ups` (`0463:ffff`) using the `devic.es/eaton-ups` extended resource from Generic Device Plugin.
    - `exporter` (`ghcr.io/druggeri/nut_exporter`): Exposes UPS metrics on `:9199/ups_metrics?ups=ups`.
- **Port**: `3493` (NUT protocol), `9199` (Prometheus metrics)
- **UPS Name**: `ups`
- **Users** (synced from OpenBao `secret/cl02tl/nut-server/users` via `ExternalSecret/nut-server-users`):
    - `admin`: Primary/master user with command permissions.
    - `upsclient`: Secondary user for Talos nodes and Linux clients.
    - `monuser` (password `secret`): Compatible with Synology DSM's default UPS client.

### Talos Kubernetes Nodes (`cl01tl` & `cl02tl`)

- **System Extension**: `siderolabs/nut-client` and `siderolabs/tailscale` included in the Talos Image Factory schematics (`8dfdcc6b6e1d7bfa56413d35779f7ecf9dcd607bc3b1bf321022f2a3981a7889` for ARM64 RPis — also includes `siderolabs/usb-audio-drivers`, `f4349dcbef28747e322c54118ff80d982d4046ae1874c052918714d2dbbd2ae9` for AMD64 NUCs).
- **Machine Config**: Configured via SOPS-encrypted `infrastructure/talos/patches/nut.sops.yaml`:
    ```yaml
    apiVersion: v1alpha1
    kind: ExtensionServiceConfig
    name: nut-client
    configFiles:
        - content: |-
              MONITOR ups@nut.alexlebens.dev:3493 1 upsclient <password> secondary
              SHUTDOWNCMD "/sbin/poweroff"
              POWERDOWNFLAG /etc/killpower
          mountPath: /usr/local/etc/nut/upsmon.conf
    ```

### Synology NAS (`ps02sn`)

- In DSM: **Control Panel > Hardware & Power > UPS**.
- Check **Enable UPS support** and select **Synology UPS server**.
- Network UPS server IP: `10.237.0.35`
- Set **Time before DiskStation enters Standby Mode**: Customize to **8 minutes**.

### Power Domain Isolation: PiBox NAS (`ps10rp`)

The PiBox NAS ([`ps10rp`](./Raspberry%20Pi/ps10rp.md)) is intentionally **isolated** from this Eaton UPS:

- **Separate Power Domain**: `ps10rp` resides on an isolated network segment (`192.168.5.0/24`) and separate electrical circuit. Connecting it to the rack UPS over Tailscale would cause false-positive shutdowns during rack-specific power outages while `ps10rp`'s mains power remains active.
- **Power Loss Resilience**: Configured with 2× 2.5" SATA SSDs in RAID 1, modern journaled filesystems (ext4), and PostgreSQL WAL crash recovery, ensuring data consistency across unexpected power interruptions.
- **Future Plan**: A dedicated, localized UPS will be deployed directly for `ps10rp`'s power domain in the future if required.

## Observability

- **Prometheus**: Scraped locally on `cl02tl` via `nut-server` `ServiceMonitor` (`/ups_metrics?ups=ups`, relabeled to `job="nut-exporter"`) and remote-written to Thanos with `cluster="cl02tl"`.
- **Grafana Dashboard**: `Eaton UPS` (`eaton-ups-telemetry`) dashboard in the System folder tracking:
    - UPS state (Online, On Battery, Low Battery)
    - Battery charge percentage and remaining runtime
    - Output load (%) and real power draw (W)
    - Line voltage (V) and AC frequency (Hz)
    - Internal battery string voltage and temperature

### Future Home Assistant Integration

To integrate with Home Assistant later:

1. In Home Assistant: **Settings > Devices & Services > Add Integration > Network UPS Tools (NUT)**.
2. Host: `nut.alexlebens.dev` (`10.237.0.35`), Port: `3493`.
3. Username: `upsclient` (or `admin`), Password: configured password.
4. Entities will auto-populate for battery sensors, power draw, and binary outage sensors for automations (e.g. ntfy push alerts).

## Vendor Information

[Product Page](https://www.eaton.com/us/en-us/skuPage.5PX1500RTG2.html){ .md-button .md-button--primary }

### General specifications

| Specification        | Value                                                        |
| -------------------- | ------------------------------------------------------------ |
| Product Name         | Eaton 5PX G2 UPS                                             |
| Catalog Number       | 5PX1500RTG2                                                  |
| UPC                  | 743172105776                                                 |
| Product Length/Depth | 17.6 in                                                      |
| Product Height       | 3.4 in                                                       |
| Product Width        | 17.2 in                                                      |
| Product Weight       | 50.7 lb                                                      |
| Warranty             | 3 year on electronics, 3 year on batteries with registration |
| Compliances          | CE Marked<br>REACH                                           |
| Certifications       | cULus<br>RoHS<br>NOM<br>ENERGY STAR certified<br>IEC 62040-1 |
| Global Catalog       | 5PX1500RTG2                                                  |
| Product Type         | UPS                                                          |

### Battery

| Specification               | Value                                                                                                                      |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Battery management          | ABM technology (3-stage charging extends battery service life by 50% and provides advance warning for battery replacement) |
| Battery replacement         | User replaceable EBP-1613                                                                                                  |
| Battery type                | Sealed, lead-acid                                                                                                          |
| Extended battery capability | Add up to 4 extended battery modules (EBM). Part number 5PXEBM48RTG2                                                       |

### Electrical output

| Specification | Value            |
| ------------- | ---------------- |
| Receptacle    | (8) 5-15R        |
| Topology      | Line-interactive |
| Wattage       | 1440 W           |
| VA rating     | 1440 VA          |

### Electrical input

| Specification         | Value    |
| --------------------- | -------- |
| Input connection      | 5-15P    |
| Input cord length     | 10 ft    |
| Input nominal voltage | 120V     |
| Nominal frequency     | 50/60 Hz |
| Input power factor    | 1        |
