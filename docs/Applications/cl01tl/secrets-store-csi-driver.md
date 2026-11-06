---
title: Secrets Store CSI driver
description: >-
    Secrets Store CSI driver for Kubernetes secrets - Integrates secrets stores with Kubernetes via a CSI volume.
icon: simple/kubernetes
---

<h1 align="center">Secrets Store CSI driver</h1>

<figure markdown="span">
  ![Secrets Store CSI driver](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Integrates secrets stores with Kubernetes via a CSI volume.</figcaption>
</figure>

</br>

## Notes

The Secrets Store CSI driver mounts secrets, keys, and certificates stored in enterprise secret management backends directly into Kubernetes pod volumes. Once the volume is attached, the data is decrypted and mounted into the pod's file system without persisting plaintext values to etcd.

In the cl01tl homelab cluster, the driver is paired with the OpenBao provider to mount sensitive structured configuration files (such as YAML and JSON files) into applications like [SearXNG](./searxng.md) and [slskd](./slskd.md).

### Key Features

- **Direct Secret Volume Mounting:** Mounts secrets directly from external providers into container filesystems without exposing cleartext values in Kubernetes Secret objects.
- **OpenBao Integration:** Facilitates identity-based secret access using cluster service account tokens against [OpenBao](./openbao.md).
- **DaemonSet Architecture:** Operates as a node daemonset interacting directly with the Kubelet plugin registration socket.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `12m` CPU / `50Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v1.6.2`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/secrets-store-csi-driver)
- **App Sources:**
    - [github.com/kubernetes-sigs/secrets-store-csi-driver](https://github.com/kubernetes-sigs/secrets-store-csi-driver)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver-crds](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fcsi-secrets-store%2Fdriver-crds)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Fcsi-node-driver-registrar](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Fcsi-node-driver-registrar)
    - [explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Flivenessprobe](https://explore.ggcr.dev/?repo=registry.k8s.io%2Fsig-storage%2Flivenessprobe)
    - [github.com/kubernetes-sigs/secrets-store-csi-driver/tree/main/charts/secrets-store-csi-driver](https://github.com/kubernetes-sigs/secrets-store-csi-driver/tree/main/charts/secrets-store-csi-driver)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
