---
title: Synology NAS
description: 2U, 12 bay, Networked Attached Storage
icon: material/server-network-outline
---

<h1 align="center">Synology RS2418RP+</h1>

<figure markdown="span">
  ![Synology RS2418RP+](/images/devices/synology-RS2418RP.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Business level 2U, 12 bay, Networked Attached Storage device that provides primary storage for both the homelab and personal storage.</figcaption>
</figure>

<div align="center">
  <a href="https://synology.alexlebens.dev/" class="md-button md-button--app">Device Web Page</a>
</div>

</br>

## Notes

Bought on Amazon on Mar 2, 2021, [here's the order link](https://www.amazon.com/dp/B07BVBSKRV).

Primary backing storage device. All 12 bays are filled with 8TB and 12TB HDDs. A few have needed replacement. Currently `/volume1` is 88T usable and usage is around 72T.

Configured as RAID6 (SHR-2), providing 2 parity drives.

I do not really use any of the extra features of the NAS. Its primary purpose is to provide NFS endpoints as well as Time Machine backups.

The synology-bond.alexlebens.dev address is a bond of 2 10GBe ports to provide theoretically 20GBe and redundant access and should be used for any storage access.

For headless Docker Compose management, non-root socket persistence, and CI/CD deployment configuration, see the [Synology Docker & GitOps Setup Guide](../Infrastructure/Configuration/synology-docker.md). For raising `nfsd`'s block size ceiling to 1 MiB, see [Synology NFS Block Size Tuning](../Infrastructure/Configuration/synology-nfs-tuning.md).

### Replacement

Since Synology is not a good company I have been thinking about replacement. The number of drives plus its age make it expensive to power. Ideally shrinking to a 8 bay NAS is the goal.

Ubiquity is a possible alternative since they are now providing a low cost "dumb" NAS that only provides NFS. However the current 8 bay option is limited to NFSv3 and no iSCSI.

I've mostly considered building a whitebox running either TrueNAS or a stable Linux OS and manually managing the server.

## Vendor Information

[Fact Sheet](https://global.download.synology.com/download/Document/Hardware/DataSheet/RackStation/18-year/RS2418+/enu/Synology_RS2418_RP__Plus_Data_Sheet_enu.pdf){ .md-button .md-button--primary }

### Hardware specifications

| Specification              | Value                                                                                                                                                                      |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| CPU                        | Intel Atom C3538 quad-core 2.1GHz                                                                                                                                          |
| Hardware encryption engine | Yes (AES-NI)                                                                                                                                                               |
| Memory                     | 32 GB DDR4 installed (4 GB stock, expandable up to 64 GB with 16 GB ECC UDIMM x 4)                                                                                         |
| Compatible drive type      | 12 x 3.5" or 2.5" SATA SSD/HDD (drives not included)                                                                                                                       |
| Hot swappable drive        | Yes                                                                                                                                                                        |
| External port              | • 2 x USB 3.0 port<br>• 1 x Expansion port                                                                                                                                 |
| Size (HxWxD)               | • 88 x 430.5 x 664 mm (RS2418+)<br>• 88 x 482 x 696 mm (RS2418+ with server ears)<br>• 88 x 430.5 x 692 mm (RS2418RP+)<br>• 88 x 482 x 724 mm (RS2418RP+ with server ears) |
| Weight                     | • 13.22 kg (RS2418+)<br>• 13.85 kg (RS2418RP+)                                                                                                                             |
| LAN                        | 4 x 1GbE (RJ-45)                                                                                                                                                           |
| PCIe 3.0 slot              | • x8 slot x 1 (4-lane)<br>• High-performance network interface card support<br>• M.2 SATA SSD adapter card support                                                         |
| Wake on LAN/WAN            | Yes                                                                                                                                                                        |
| Scheduled power on/off     | Yes                                                                                                                                                                        |
| System fan                 | 4 (80 x 80 x 25 mm)                                                                                                                                                        |
| AC input power voltage     | 100V to 240V AC                                                                                                                                                            |
| Power frequency            | 50/60Hz, single phase                                                                                                                                                      |
| Operating temperature      | 5°C to 35°C (40°F to 95°F)                                                                                                                                                 |
| Storage temperature        | -20°C to 60°C (-5°F to 140°F)                                                                                                                                              |
| Relative humidity          | 5% to 95% RH                                                                                                                                                               |
| Maximum operating altitude | 5,000 m (16,400 ft)                                                                                                                                                        |

### General DSM specifications

| Specification           | Value                                                                                                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Networking protocol     | SMB, AFP, NFS, FTP, WebDAV, CalDAV, iSCSI, Telnet, SSH, SNMP, VPN (PPTP, OpenVPN ™, L2TP)                                                                             |
| File system             | • Internal: Btrfs, ext4<br>• External: Btrfs, ext4, ext3, FAT, NTFS, HFS+, exFAT6                                                                                     |
| Supported RAID type     | Synology Hybrid RAID (SHR), Basic, JBOD, RAID 0, RAID 1, RAID 5, RAID 6, RAID 10                                                                                      |
| Storage management      | • Maximum internal volumes: 512<br>• Maximum iSCSI targets: 32<br>• Maximum iSCSI LUNs: 256<br>• iSCSI LUN clone/snapshot support                                     |
| SSD cache               | SSD read-write cache support                                                                                                                                          |
| File sharing capability | • Maximum local user accounts: 2,048<br>• Maximum local groups: 256<br>• Maximum shared folders: 512<br>• Maximum concurrent SMB/NFS/AFP/FTP connections: 1,000       |
| Privilege               | Windows Access Control List (ACL), application privilege                                                                                                              |
| Directory service       | Windows® AD integration: Domain users login via SMB/NFS/AFP/FTP/File Station, LDAP integration                                                                        |
| Virtualization          | VMware vSphere® 6.5, Microsoft Hyper-V®, Citrix®, OpenStack®                                                                                                          |
| Security                | Firewall, encrypted shared folder, SMB encryption, FTP over SSL/TLS, SFTP, rsync over SSH, login auto block, Let's Encrypt support, HTTPS (Customizable cipher suite) |
| Supported client        | Windows 7 and 10, Mac OS X® 10.11 onwards                                                                                                                             |
| Supported browser       | Chrome®, Firefox®, Internet Explorer® 10 onwards, Safari® 10 onwards; Safari (iOS 10 onwards), Chrome (Android™ 6.0 onwards)                                          |
| Interface Language      | English, Deutsch, Français, Italiano, Español, Dansk, Norsk, Svensk, Nederlands, Русский, Polski, Magyar, Português do Brasil, Português Europeu, Türkçe, Český       |
