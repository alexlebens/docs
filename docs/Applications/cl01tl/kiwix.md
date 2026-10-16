---
title: Kiwix
description: >-
    Kiwix is an open-source software that allows you to have the whole Wikipedia at your fingertips.
icon: simple/kiwix
---

<h1 align="center">Kiwix</h1>

<figure markdown="span">
  ![Kiwix](/images/logos/kiwix.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Kiwix](/images/logos/kiwix-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A open source software that allows you to have the whole Wikipedia at your fingertips.</figcaption>
</figure>

<div align="center">
  <a href="https://kiwix.alexlebens.dev" class="md-button md-button--app">Kiwix</a>
</div>

</br>

## Notes

Kiwix is an offline content reader and server that provides full offline access to Wikipedia, Project Gutenberg, and other educational wikis and reference collections without an internet connection.

### Key Features

- **Offline Content Serving:** Serves `.zim` compressed archive files over HTTP using `kiwix-serve`.
- **Comprehensive Knowledge Base:** Hosts multi-gigabyte wiki dumps including full Wikipedia collections with media, Wiktionary, Wikisource, Wikibooks, ArchWiki, The World Factbook, and Survivor Library.
- **Automated Ingestion via qBittorrent:** Integrates with [qBittorrent](./qbittorrent.md) using a dedicated category that downloads and seeds new and updated `.zim` files directly into the shared library storage.
- **Hardened Read-Only Workload:** Pod runs as non-root with a read-only root filesystem, dropped Linux capabilities, and mounts the library share in read-only mode.

### Architecture & Storage Topology

- **Storage Backend:** Media archives are mounted via an NFS PersistentVolume (`kiwix-nfs-storage`) pointing directly to `/volume2/Data/Kiwix` on the Synology NAS (`synology-bond.alexlebens.dev`), allowing concurrent direct access and continuous seeding from qBittorrent without intermediate file copies.
- **Search & Indexing:** `kiwix-serve` natively handles search indexing directly against the compressed `.zim` archives using internal Xapian indexes.

## Deployed Resources

| Component              | Details                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Compute (Requests)** | `1m` CPU / `10Mi` Memory                                    |
| **Storage Requested**  | 1Gi (PVC request) &mdash; NFS Mount (`/volume2/Data/Kiwix`) |
| **Connectivity**       | HTTPRoute via traefik-gateway (`kiwix.alexlebens.dev`)      |
| **Observability**      | Blackbox Probe                                              |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `3.8.2`
- **Chart Source:** [Link](http://gitea-http.gitea:3000/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/kiwix)
- **App Sources:**
    - [github.com/kiwix](https://github.com/kiwix)
    - [github.com/kiwix/kiwix-tools/pkgs/container/kiwix-serve](https://github.com/kiwix/kiwix-tools/pkgs/container/kiwix-serve)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
