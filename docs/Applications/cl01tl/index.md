---
title: cl01tl
description: High-availability Kubernetes cluster running Talos Linux
icon: simple/kubernetes
---

# cl01tl Kubernetes Cluster

`cl01tl` is the primary bare-metal Kubernetes cluster running [Talos Linux](talos.md). Workloads, networking, storage, and configurations are declaratively managed via GitOps using [Argo CD](argocd.md) and the root [Stack](stack.md) application.

---

## Core Infrastructure & Services

<div class="grid cards" markdown>

- :simple-argo:{ .lg .middle } **[GitOps & Deployments](argocd.md)**

    ***

    Continuous deployment managed by [Argo CD](argocd.md) and the root [Stack](stack.md) App-of-Apps pattern.

- :simple-cilium:{ .lg .middle } **[Networking & Ingress](cilium.md)**

    ***

    eBPF-powered CNI with [Cilium](cilium.md), [Traefik](traefik.md) ingress, and [Cert-Manager](cert-manager.md) automated TLS.

- :simple-ceph:{ .lg .middle } **[Storage](rook-ceph.md)**

    ***

    Distributed block, shared filesystem, and object storage provided by [Rook-Ceph](rook-ceph.md) and [Democratic-CSI](democratic-csi-synology-iscsi.md).

- :simple-prometheus:{ .lg .middle } **[Observability](kube-prometheus-stack.md)**

    ***

    Full-stack metrics, logging, and tracing powered by [Prometheus](kube-prometheus-stack.md), [Grafana](grafana-operator.md), [Thanos](thanos.md), and [Loki](loki.md).

</div>

## All Applications

Browse the left sidebar navigation for complete documentation, endpoints, schedules, and configurations for all services running on `cl01tl`.
