---
title: Democratic CSI
description: >-
    Democratic CSI implements the CSI (container storage interface) spec providing storage for various container orchestration systems.
icon: material/harddisk
---

<h1 align="center">Democratic CSI</h1>

<figure markdown="span">
  ![Democratic CSI](../images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Implements the CSI (container storage interface) spec providing storage for various container orchestration systems.</figcaption>
</figure>

</br>

## Notes

Used for applications that need to store a lot of data, but not over the NFS connection. Examples include metrics and logging storage. Also used as backing storage for [Garage](./garage-operator.md) Cluster A.

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../Infrastructure/daily.md) and [Weekly Schedules](../Infrastructure/weekly.md) pages._

## Guides

- [Resizing An Erroring iSCSI Disk](../Guides/Democratic CSI/resize-disk.md)

## Sources

- **Version:** `v1.9.4`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/democratic-csi-synology-iscsi)
- **App Sources:**
    - [github.com/democratic-csi/democratic-csi](https://github.com/democratic-csi/democratic-csi)
    - [github.com/democratic-csi/charts/tree/master/stable/democratic-csi](https://github.com/democratic-csi/charts/tree/master/stable/democratic-csi)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
