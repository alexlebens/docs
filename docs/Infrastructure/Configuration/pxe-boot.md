---
title: PXE Boot & Recovery (ps02sn)
description: Out-of-band PXE network boot stack on ps02sn for installing and recovering amd64 Intel NUC and arm64 Raspberry Pi Talos Linux nodes
icon: material/lan-connect
---

<h1 align="center">PXE Boot &amp; Recovery on ps02sn</h1>

<figure markdown="span">
  ![Talos Linux](/images/logos/talos.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Out-of-band <code>dnsmasq</code> + Caddy PXE stack on <code>ps02sn</code> (<code>10.232.1.61</code>) for disk-first Talos Linux install and recovery across <code>cl01tl</code>, <code>cl02tl</code>, and <code>cl03tl</code>.</figcaption>
</figure>

</br>

## Overview

All Talos Linux nodes **boot from local disk first** and persist state on disk (`STATE` + `EPHEMERAL`). PXE is used solely to **install new nodes, rebuild wiped nodes, and recover broken ones**.

- **Out-of-band host:** Runs in Docker Compose on `ps02sn` (`10.232.1.61`) via [Komodo Periphery](synology-docker.md) from `infrastructure/hosts/ps02sn/pxe/`.
- **No secrets on `ps02sn`:** Nodes PXE-boot Talos into RAM **maintenance mode**; machine configs containing cluster CAs and tokens are pushed manually from the host via `talosctl apply-config --insecure`.
- **Related Plans:** [cl02tl Raspberry Pi PXE Boot (Archived)](../Plans/cl02tl-rpi-pxe-boot.md) · [cl02tl Platform Rollout (Archived)](../Plans/cl02tl-platform-rollout.md) · [USB Device Passthrough (cl02tl)](usb-device-passthrough.md)

```mermaid
sequenceDiagram
    participant N as Node (blank or wiped disk)
    participant DHCP as DHCP (UDM-Pro / dnsmasq proxy)
    participant TFTP as dnsmasq TFTP (ps02sn:69)
    participant HTTP as Caddy HTTP (ps02sn:8080)
    participant Op as Operator (host)
    N->>N: Disk empty, falls through to network
    N->>DHCP: DHCP discover (PXE)
    DHCP-->>N: next-server 10.232.1.61 + arch bootfile
    N->>TFTP: ipxe.efi (amd64) or u-boot.bin + pxelinux.cfg/default + Talos Image/initramfs (arm64)
    N->>HTTP: boot.ipxe -> /talos/<version>/amd64/{vmlinuz,initramfs.xz} (amd64 only)
    N->>N: Talos boots into RAM (maintenance mode)
    Op->>N: talosctl apply-config --insecure
    N->>N: Installs to local disk & reboots from disk
```

---

## `ps02sn` Stack Components

Deployed from `infrastructure/hosts/ps02sn/pxe/compose.yaml`:

| Container         | Role                                                                                                                                                                                                                                                                                                                            | Ports / Volumes                                                                     |
| :---------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------- |
| **`pxe-dnsmasq`** | TFTP server + proxyDHCP (Tanuki VLAN 3 only)                                                                                                                                                                                                                                                                                    | `network_mode: host` (`UDP/69`, `UDP/67,4011`); `/volume1/docker/pxe/tftpboot` (ro) |
| **`pxe-http`**    | Caddy static HTTP serving `boot.ipxe`, `vmlinuz`, and `initramfs.xz`                                                                                                                                                                                                                                                            | `TCP/8080`; `/volume1/docker/pxe/www/talos` (ro)                                    |
| **`pxe-sync`**    | Resolves Image Factory schematics (`schematics/{amd64,arm64}.yaml`), downloads `vmlinuz` + `initramfs.xz` for the version pinned in `boot.ipxe`, and syncs RPi 4 U-Boot TFTP assets (`start4.elf`, `fixup4.dat`, `bcm2711-rpi-4-b.dtb`, `config.txt`, `pxelinux.cfg/default`, uncompressed `talos/Image`, `talos/initramfs.xz`) | `/volume1/docker/pxe/www/talos`, `/volume1/docker/pxe/tftpboot` (rw, UID `100:100`) |

### Prerequisites on `ps02sn`

1. Disable Synology's built-in TFTP service (**Control Panel → File Services → TFTP**) so `pxe-dnsmasq` can bind `UDP/69`.
2. Ensure `/volume1/docker/pxe/www/talos` and `/volume1/docker/pxe/tftpboot` are writable by UID `100:100`.
3. Stage these files in `/volume1/docker/pxe/tftpboot/`:
    - **`amd64` (`cl01tl` / `cl03tl` NUCs):** `ipxe.efi`
    - **`arm64` (`cl02tl` RPi 4):** Fully managed automatically by `pxe-sync` (`sync.py`) — downloads and patches Debian `u-boot-rpi` (`2025.01-3+deb13u1`, `rpi_4/u-boot.bin`) with raised load addresses (`pxefile_addr_r=0x05500000`, `fdt_addr_r=0x05600000`, `ramdisk_addr_r=0x05700000`), fetches `start4.elf`, `fixup4.dat`, and `bcm2711-rpi-4-b.dtb` from `raspberrypi/firmware/stable`, writes `config.txt` and `pxelinux.cfg/default`, decompresses `talos/Image` (`ARMd`) from EFI `zboot` `kernel-arm64`, mirrors `talos/initramfs.xz`, and removes legacy `RPI_EFI.fd`, `ipxe-arm64.efi`, `cmdline.txt`, and `talos/vmlinuz`. _(Siderolabs's `sbc-raspberrypi` U-Boot disables PXE via `CONFIG_BOOTMETH_DISTRO_PXE=n`, and Debian `2025.01`'s default `0x02700000` `ramdisk_addr_r` is overwritten by Talos's 72.2 MiB uncompressed `Image`.)_

---

## UniFi Network & Firewall Configuration

| Network                              | VLAN | Subnet          | Network Boot Method                     | Bootfile                          |
| :----------------------------------- | :--- | :-------------- | :-------------------------------------- | :-------------------------------- |
| `Tanuki` _(shared, legacy `cl01tl`)_ | `3`  | `10.232.0.0/22` | `dnsmasq` **proxyDHCP** on `ps02sn`     | `ipxe.efi`                        |
| `cl01tl` _(migration target)_        | `4`  | `10.236.0.0/24` | UniFi DHCP Option 66/67 (`10.232.1.61`) | `ipxe.efi`                        |
| `cl02tl`                             | `5`  | `10.238.0.0/24` | UniFi DHCP Option 66 (`10.232.1.61`)    | _(none — native RPi 4 TFTP boot)_ |
| `cl03tl`                             | `6`  | `10.240.0.0/24` | UniFi DHCP Option 66/67 (`10.232.1.61`) | `ipxe.efi`                        |

> [!WARNING]
> **UniFi Option 66 (TFTP Server) & manual DHCP options:** The `filipowm/unifi` OpenTofu provider (`infrastructure/tofu/unifi/`) sets `dhcpd_boot_server` and `dhcpd_boot_filename`, but does **not** expose UniFi's separate **TFTP Server** field. Set **TFTP Server = `10.232.1.61`** manually in the UniFi UI on each dedicated cluster VLAN (`cl02tl`, `cl03tl`, etc.), and re-verify both **TFTP Server** and **NTP** options after any `tofu/unifi` update to that network (UniFi can clear unmanaged options on apply).

- **UDM-Pro Firewall:** Allow each cluster VLAN → `ps02sn` (`10.232.1.61`) on `UDP/69` (TFTP) and `TCP/8080` (HTTP), plus `Established/Related` return traffic.
- **Quick verification from any VLAN:**
    ```zsh
    tftp 10.232.1.61 -c get config.txt
    curl -fsSI "http://10.232.1.61:8080/talos/<version>/arm64/vmlinuz"
    ```

---

## One-Time Hardware Prep

### Raspberry Pi 4 (`arm64`)

Boot once with a temporary Raspberry Pi OS Lite SD card, record the wired MAC (`ip -br link show eth0`), and update the EEPROM:

```bash
sudo TERM=xterm-256color rpi-eeprom-config --edit
```

```ini
BOOT_ORDER=0xf21
TFTP_PREFIX=0
```

- `0xf21` tries SD card (`1`) first, then network (`2`), then restarts (`f`).
- `TFTP_PREFIX=0` lets all Pis share `/volume1/docker/pxe/tftpboot/`.
- Reboot once (`sudo reboot`) to commit the EEPROM change, verify with `rpi-eeprom-config`, then power off.

> [!IMPORTANT]
> **Zero brand-new SD cards before first PXE boot.** Factory 64 GB SD cards ship with exFAT/FAT32 partitions. Because `clusters/cl02tl/talos/patches/common.yaml` uses `wipe: false`, Talos will hang mid-install unless the first 16 MB are zeroed:
>
> ```zsh
> diskutil unmountDisk /dev/diskN
> sudo dd if=/dev/zero of=/dev/rdiskN bs=1m count=16
> diskutil eject /dev/diskN
> ```
>
> Also note that RPi 4 boards can probe the SD card as `mmcblk0` or `mmcblk1` (handled via `disk.transport == "mmc"`) and the NIC as `end0` (Device Tree) or `enabcm6e4ei0` (ACPI, both listed in Cilium's `devices:`).

### Intel NUC (`amd64`)

Set BIOS boot order to **internal NVMe first, UEFI IPv4 PXE second**.

---

## Installing or Recovering a Node

1. Connect the node (with blank/zeroed system disk) to its cluster VLAN and reserve a static DHCP IP in UniFi outside the dynamic pool (`.100–.200`).
2. Power on and watch `docker logs -f --tail 20 pxe-dnsmasq` on `ps02sn` until `autoexec.ipxe` (Pi) or `boot.ipxe` (NUC) is fetched.
3. Verify Talos maintenance mode and target disk from the host:
    ```zsh
    talosctl version -e <node-ip> -n <node-ip> --insecure
    talosctl get disks -e <node-ip> -n <node-ip> --insecure
    ```
    > [!TIP]
    > Confirm `mmcblk0` or `mmcblk1` (`TRANSPORT: mmc`) appears before applying config. If only `loop0`–`loop5` appear, the microSD card is not seated — `apply-config` will hang waiting for `disk.transport == "mmc"`.
4. Generate and apply the machine config from `/Users/alexlebens/projects/infrastructure`:
    ```zsh
    TALOS_CLUSTER=<cluster> mise run talos:config:gen <node>
    talosctl apply-config --insecure -e <node-ip> -n <node-ip> --file clusters/<cluster>/talos/generated/<node>.yaml
    ```
5. Wait ~3–5 minutes (on RPi 4, `TimeSyncConfig` waits up to `2m0s` for NTS sync) and confirm the node rebooted from local disk over mTLS:
    ```zsh
    talosctl version --context <cluster> -e <node-ip> -n <node-ip>
    ```
    > [!NOTE]
    > **Expected install behavior on `:50000`:** Right after `apply-config --insecure`, `machined` shuts down the maintenance-mode `apid` while downloading and writing the schematic image to disk, so `:50000` returns `connection refused` (TCP RST) for ~2–4 minutes until reboot. If power-cycling afterwards returns `x509: certificate signed by unknown authority`, the install did not complete and the node fell back to PXE maintenance mode — re-check `talosctl get disks --insecure`.
    > [!NOTE]
    > **Why U-Boot + `booti` TFTP boot (no EDK2 / `RPI_EFI.fd` and no direct `start4.elf` kernel load):**
    >
    > - `pftf/RPi4` EDK2 (`RPI_EFI.fd`) boots in UEFI mode, so Talos `NewAuto()` installs `sd-boot` instead of **GRUB** — breaking `talosctl upgrade` under U-Boot (read-only `efivarfs`) and risking the `1`-CPU / `~2.8 GiB`-RAM ACPI fallback.
    > - Direct `start4.elf` TFTP cannot download Talos's `141 MB` `initramfs.xz` due to its 16-bit TFTP block counter limit (~91.7 MiB max).
    > - Loading `u-boot.bin` (~600 KB) over `start4.elf` TFTP and booting the decompressed `talos/Image` + `talos/initramfs.xz` via `pxelinux.cfg/default` (`booti`) bypasses the 91.7 MiB cap while staying in pure non-UEFI Device Tree mode so Talos installs **GRUB** with all `4` CPUs and `~7.6 GiB` RAM.
    >   Always verify capacity after joining:
    >
    > ```zsh
    > kubectl --context=agent-readonly@cl02tl get nodes -o custom-columns=NAME:.metadata.name,CPU:.status.capacity.cpu,MEM:.status.capacity.memory
    > ```
6. Remove temporary generated configs when finished:
    ```zsh
    mise run talos:config:clean
    ```

> [!CAUTION]
> On `cl01tl` NUCs, confirm `diskSelector` targets only the OS NVMe so a rebuild never wipes Ceph OSD or TopoLVM drives.

---

## Keeping PXE Images Current

- Renovate opens a PR updating `talos_version` in `infrastructure/hosts/ps02sn/pxe/boot.ipxe` (merge after upgrading clusters).
- Komodo redeploys `hosts/ps02sn/pxe/`, and `pxe-sync` automatically downloads the new `vmlinuz` + `initramfs.xz` while retaining the previous version directory for rollback.
