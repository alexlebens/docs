---
title: RPI Local Routing
description: Routing settings on Raspberry Pi nodes
icon: simple/raspberrypi
---

<h1 align="center">RPI Local Routing</h1>

<figure markdown="span">
  ![Raspberry Pi 4](../../images/devices/raspberry-pi-4.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Documentation for routing setting on ps08rp and ps09rp.</figcaption>
</figure>

</br>

### Reason

Since the cluster is using BGP and the RaspberryPis are on its VLAN I need to create routes that allow them to persist the route with multi-path ECMP.

### Deployment

To do that I have created a systemd oneshot to manage this route.

On the hosts the file is:
/etc/systemd/system/cluster-routes.service

With the contents:

```
[Unit]
Description=Static Route for Kubernetes LoadBalancer Subnet
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/sbin/ip route replace 10.234.0.0/24 nexthop via 10.232.1.21 dev eth0 weight 1 nexthop via 10.232.1.22 dev eth0 weight 1 nexthop via 10.232.1.23 dev eth0 weight 1
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

### Possible Mitigation

This should likely not be necessary if I move all my non cluster devices to a separate VLAN. A dedicated VLAN per cluster seems like a good practice to follow in the future.
