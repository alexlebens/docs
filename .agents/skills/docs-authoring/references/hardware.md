# Hardware & Device Page Template (`docs/Hardware/**/<device>.md`)

Pages under `docs/docs/Hardware/` (including `Mini PC/`, `Raspberry Pi/`, `Ubiquity/`, `IoT/`, and root-level appliances like NAS/UPS) document physical homelab hardware and specifications.

## Reference Template

```markdown
---
title: <Device Title>
description: <Short description of device role and model>
icon: <lucide/hard-drive, material/server-network-outline, etc.>
---

<h1 align="center"><Device Model / Hostname></h1>

<figure markdown="span">
  ![<Device Model>](/images/devices/<device-image>.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption><Brief caption describing the hardware and its purpose in the homelab.></figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.dev/goto/<uid>?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
  <a href="https://<device>.alexlebens.dev/" class="md-button md-button--app">Device Web Page</a>
</div>

</br>

## Notes

<Deployment context: IP address, cluster role, storage allocation, purchase/replacement notes, and links to related applications or guides.>

### Installed Components _(Optional — for custom/upgraded nodes)_

| Component           | Model                  | Description |
| :------------------ | :--------------------- | :---------- |
| **Network Adapter** | [<Model>](https://...) | <Details>   |
| **Memory**          | [<Model>](https://...) | <Details>   |
| **Storage**         | [<Model>](https://...) | <Details>   |

## Vendor Information

[Product Page](https://vendor.example.com/product){ .md-button .md-button--primary }

### Specifications

| Specification | Value  |
| :------------ | :----- |
| Processor     | <CPU>  |
| Memory        | <RAM>  |
| Storage       | <Disk> |
| Networking    | <NIC>  |
```
