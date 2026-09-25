---
title: Resizing An Erroring iSCSI Disk
description: Steps followed to resize iSCSI disks
icon: lucide/server
---

[Application Docs](../../Applications/cl01tl/democratic-csi-synology-iscsi){ .md-button }

## Resizing the Disk

There is an issue resizing iSCSI disks. The following GitHub issue has instructions on how to manually resize if a permissions error is thrown.

[github.com/democratic-csi/democratic-csi/issues/491#issuecomment-3778463893](https://github.com/democratic-csi/democratic-csi/issues/491#issuecomment-3778463893)

### Steps

1.  Exec into the iSCSI node pod for the node where the volume is being attached. This can be done either through [Headlamp](../../Applications/cl01tl/headlamp) or the following command.

    ```bash
    kubectl -n democratic-csi-synology-iscsi -it <pod name> -- bash
    ```

2.  Find the path in the pod where the volume is mounted, _this should be in the error logs_, and the disk name.

3.  Unmount the path of the volume.

    ```bash
    umount <path>
    ```

4.  Manually resize the disk.

    ```bash
    resize2fs /dev/<disk name>
    ```

5.  Receive the error that the file-system isn't clean, press `y` to optimize

6.  Run file check on the disk

    ```bash
    fsck -f /dev/<disk name>
    ```

7.  Ensure the above comes back clean

8.  Rerun the resize again. This time it should be healthy.

    ```bash
    resize2fs /dev/<disk name>
    ```

9.  Restart pod that is mounting the disk
