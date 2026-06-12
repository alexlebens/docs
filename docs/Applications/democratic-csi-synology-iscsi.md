---
title: Democratic CSI
description: >-
    Democratic CSI implements the CSI (container storage interface) spec providing storage for various container orchestration systems.
icon: material/harddisk
---

<h1 align="center">Democratic CSI</h1>

<figure markdown="span">
  ![Democratic CSI](../images/logos/kubernetes.webp){ width="300" .no-image-shadow }
  <figcaption>Implements the CSI (container storage interface) spec providing storage for various container orchestration systems.</figcaption>
</figure>

</br>

## Notes

Used for applications that need to store a lot of data, but not over the NFS connection. Examples include metrics and logging storage.

## Issues

### Resizing the Prometheus disk

There is an issue resizing iSCSI disks. The following GitHub issue has instructions on how to manually resize if a permissions error is thrown.

[github.com/democratic-csi/democratic-csi/issues/491#issuecomment-3778463893](https://github.com/democratic-csi/democratic-csi/issues/491#issuecomment-3778463893)

1. Exec into the iSCSI node pod for the node where the volume is being attached.
2. Find the path where the volume is mounted, this should be in the error, and the disk name
3. `umount <path>`
4. `resize2fs /dev/<disk name>`
5. Receive the error that the filesystem isn't clean, press y to optimize
6. `fsck -f /dev/<disk name>`
    - Ensure the above comes back clean
    - `resize2fs /dev/sdb`
    - Restart pod that is mounting the disk

## Sources

- **Version:** `v1.9.4`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/democratic-csi-synology-iscsi)
- **App Sources:**
    - [github.com/democratic-csi/democratic-csi](https://github.com/democratic-csi/democratic-csi)
    - [github.com/democratic-csi/charts/tree/master/stable/democratic-csi](https://github.com/democratic-csi/charts/tree/master/stable/democratic-csi)
