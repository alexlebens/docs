---
title: RPI Local Routing
description: Routing settings on Raspberry Pi nodes
icon: simple/raspberrypi
status: archived
completed: 2026-12-20
---

<h1 align="center">RPI Local Routing</h1>

<figure markdown="span">
  ![Raspberry Pi 4](/images/devices/raspberry-pi-4.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Documentation for routing setting on ps08rp and ps09rp.</figcaption>
</figure>

</br>

### Reason

> [!NOTE]
> **Archived:** This workaround is no longer needed now that `cl01tl` runs on its own dedicated VLAN 4 (`10.236.0.0/24`), separate from VLAN 3 (`10.232.0.0/22`). Traffic between `ps02sn`/`ps08rp`/`ps09rp` and `10.234.0.0/24` now routes symmetrically through the UDM-Pro without static host routes.

Since the cluster is using BGP and the RaspberryPis are on its VLAN I need to create routes that allow them to persist the route with multi-path ECMP.

### Deployment

Because `ps08rp` and `ps09rp` use `NetworkManager`, a boot-only `systemd` oneshot service can lose the route after DHCP renewals or link flaps. To ensure the ECMP route is re-applied on every interface-up and DHCP renewal event, deploy a NetworkManager dispatcher script.

On both hosts, create `/etc/NetworkManager/dispatcher.d/99-cluster-routes` (executable with `chmod +x`):

```bash
#!/bin/bash
IFACE="$1"
ACTION="$2"

if [ "$IFACE" = "eth0" ] && { [ "$ACTION" = "up" ] || [ "$ACTION" = "dhcp4-change" ]; }; then
  /sbin/ip route replace 10.234.0.0/24 \
    nexthop via 10.232.1.21 dev eth0 weight 1 \
    nexthop via 10.232.1.22 dev eth0 weight 1 \
    nexthop via 10.232.1.23 dev eth0 weight 1
fi
```

To apply and verify immediately without rebooting:

```bash
sudo /etc/NetworkManager/dispatcher.d/99-cluster-routes eth0 up
ip route show 10.234.0.0/24
```

### Possible Mitigation

This should likely not be necessary if I move all my non cluster devices to a separate VLAN. A dedicated VLAN per cluster seems like a good practice to follow in the future.
