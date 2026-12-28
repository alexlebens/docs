---
title: Cilium BGP & UniFi Routing
description: Architecture, BGP peering, and dynamic routing between Cilium eBPF Control Plane and Ubiquiti UniFi Dream Machine Pro
icon: simple/ubiquiti
---

<h1 align="center">Cilium BGP & UniFi Routing</h1>

<figure markdown="span">
  ![Ubiquiti UniFi](/images/logos/ubiquiti-unifi.webp){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Dynamic routing between Cilium eBPF Control Plane and Ubiquiti UniFi Network.</figcaption>
</figure>

</br>

### Overview

In the `cl01tl` Talos Kubernetes cluster, **Cilium** handles networking with an eBPF dataplane in native routing mode. Rather than relying on traditional Layer 2 ARP spoofing (like standard MetalLB) or running external routing daemons (such as FRRouting or BIRD), Cilium provides a native **BGP Control Plane**.

Cilium peers directly over Border Gateway Protocol (BGP) with the upstream physical gateway—a **Ubiquiti UniFi Dream Machine Pro (UDM-Pro)**. Through this peering, Cilium advertises Kubernetes `LoadBalancer` service IPs and pod subnets directly into the UniFi routing table, enabling **Equal-Cost Multi-Path (ECMP)** load balancing across all worker nodes.

---

### BGP Topology & Peering Details

BGP peering is established between each Kubernetes worker node and the UniFi UDM-Pro over standard TCP port 179:

| Parameter            | Configuration      | Description                                             |
| :------------------- | :----------------- | :------------------------------------------------------ |
| **Local ASN**        | `64513`            | Autonomous System Number for Cilium worker nodes        |
| **Peer ASN**         | `64512`            | Autonomous System Number for Ubiquiti UDM-Pro           |
| **Peer Address**     | `10.236.0.1`       | Gateway IP of the UDM-Pro on the `cl01tl` VLAN 4 subnet |
| **Transport Port**   | `179/TCP`          | Standard BGP peering port                               |
| **Address Family**   | `ipv4` / `unicast` | IPv4 unicast routing table                              |
| **Hold Time**        | `90s`              | Time before tearing down peering if keepalives cease    |
| **Keepalive Time**   | `30s`              | Frequency of BGP keepalive heartbeat packets            |
| **Connect Retry**    | `120s`             | Retry interval if a connection attempt drops            |
| **Graceful Restart** | Enabled (`120s`)   | Preserves forwarding state during agent restarts        |
| **Node Scope**       | BGP peer nodes     | Selected via `bgp-peer=true` label                      |

> [!NOTE]
> `cl01tl` runs on VLAN 4 (`10.236.0.0/24`) with `routingMode: native`, `autoDirectNodeRoutes: true`, and `directRoutingSkipUnreachable: true`. All 5 NUC nodes carry `bgp-peer=true, bgp-vlan=4` and peer with `10.236.0.1` via FRR dynamic `bgp listen range 10.236.0.0/24`.

#### Participating Nodes

All Intel NUC nodes with the `bgp-peer=true, bgp-vlan=4` labels peer with the UDM-Pro:

- `talos-8k1-aii` (`10.236.0.11`)
- `talos-wm8-yv6` (`10.236.0.12`)
- `talos-epi-gqb` (`10.236.0.13`)
- `talos-cp0-5ig` (`10.236.0.21`)
- `talos-v3c-hef` (`10.236.0.22`)

---

### LoadBalancer IP Pool & Services

Cilium manages an IP pool dedicated to Kubernetes LoadBalancer services via a `CiliumLoadBalancerIPPool` custom resource (`bgp-ip-pool`):

- **IP Range:** `10.234.0.30` – `10.234.0.39` (`/29` range within the `10.234.0.0/24` service allocation block)

When a service requests a LoadBalancer IP from this pool, Cilium assigns the address and advertises a `/32` host route to the UDM-Pro from every worker node running the BGP control plane.

#### Active Allocations

| Service IP    | Service Name          | Protocol / Ports                   | Purpose                                                      |
| :------------ | :-------------------- | :--------------------------------- | :----------------------------------------------------------- |
| `10.234.0.30` | `cilium-gateway`      | `80/TCP`, `443/TCP`                | Cilium Gateway API (Wildcard Ingress for `*.alexlebens.dev`) |
| `10.234.0.31` | `traefik`             | `80/TCP`, `443/TCP`, `443/UDP`     | Traefik Ingress Controller                                   |
| `10.234.0.32` | `blocky-dns-external` | `53/TCP+UDP`, `853/TCP`, `443/TCP` | DNS & DoT/DoH resolver                                       |
| `10.234.0.33` | `plex`                | `32400/TCP`                        | Plex Media Server direct stream                              |
| `10.234.0.35` | `cilium-ssh-gateway`  | `22/TCP`                           | Gitea Git over SSH                                           |

---

### Traffic Flow & ECMP Routing

```mermaid
graph TD
    Client["Client / Internet"] --> UDM["Ubiquiti UDM-Pro<br/>(10.236.0.1, AS 64512)"]

    subgraph BGP_ECMP["Equal-Cost Multi-Path (ECMP)"]
        UDM -. BGP Route .-> N1["talos-8k1-aii<br/>(10.236.0.11, AS 64513)"]
        UDM -. BGP Route .-> N2["talos-wm8-yv6<br/>(10.236.0.12, AS 64513)"]
        UDM -. BGP Route .-> N3["talos-epi-gqb<br/>(10.236.0.13, AS 64513)"]
        UDM -. BGP Route .-> W1["talos-cp0-5ig<br/>(10.236.0.21, AS 64513)"]
        UDM -. BGP Route .-> W2["talos-v3c-hef<br/>(10.236.0.22, AS 64513)"]
    end

    N1 --> eBPF1["Cilium eBPF socketLB"]
    N2 --> eBPF1
    N3 --> eBPF1
    W1 --> eBPF1
    W2 --> eBPF1

    eBPF1 --> Pods["Application Pods<br/>(Native PodCIDR 10.244.0.0/16)"]
```

1. **Route Learning:** The UDM-Pro receives identical BGP path advertisements for each `/32` LoadBalancer IP from all 5 NUC nodes (`10.236.0.11`, `.12`, `.13`, `.21`, `.22`).
2. **ECMP Hashing:** The UDM-Pro programs a multi-path route into its hardware/kernel routing table, distributing traffic across all 5 NUC nodes using 5-tuple flow hashing.
3. **eBPF Packet Processing:** When a packet reaches any NUC node, Cilium's eBPF socket-level load balancing (`socketLB`) intercepts the packet and translates the destination directly to the backend Pod IP, avoiding kube-proxy iptables overhead and unnecessary node hops.

---

### UniFi Network Application Configuration

To establish peering with Cilium, BGP must be enabled and configured on the UniFi Dream Machine:

1. **Enable BGP Routing:**
    - Navigate to **Settings -> Routing -> BGP**.
    - Toggle **BGP** to `Enabled`.
    - Set **Router ASN** to `64512`.

2. **Add BGP Dynamic Neighbor Range:**
    - Configure FRR on the UDM-Pro with `bgp listen range 10.236.0.0/24 peer-group K8S_WORKERS` (remote ASN `64513`), accepting peering automatically from all 5 `cl01tl` NUC nodes (`10.236.0.11`, `.12`, `.13`, `.21`, `.22`).
    - Enable **Multi-Path (ECMP)** (`maximum-paths 8`) in UniFi to ensure routes from all peers are installed concurrently.

3. **Verify Routes in UniFi:**
    - In the UniFi Network UI under **Routing Tables**, verify the advertised prefixes (`10.234.0.30/32` through `10.234.0.35/32` and worker PodCIDRs `10.244.0.0/16`) appear as dynamic BGP routes with multiple next-hops.

---

### Intra-VLAN Considerations

Previously, when `cl01tl` worker nodes and standalone hosts (`ps02sn`, `ps08rp`, `ps09rp`) shared the same L2 broadcast domain (`10.232.0.0/22`), traffic between those hosts and the LoadBalancer subnet (`10.234.0.0/24`) caused asymmetric return paths.

Now that `cl01tl` runs on its own dedicated VLAN 4 (`10.236.0.0/24`), traffic between VLAN 3 hosts and `10.234.0.0/24` routes symmetrically through the UDM-Pro and static ECMP host routes are no longer required. See the archived [RPI Local Routing](rpi-local-routing.md) page for historical reference.

---

### Kubernetes Custom Resources

The entire BGP configuration is managed as declarative GitOps code in `infrastructure/clusters/cl01tl/helm/cilium/templates/`:

#### 1. Cluster Config (`CiliumBGPClusterConfig`)

```yaml
apiVersion: cilium.io/v2
kind: CiliumBGPClusterConfig
metadata:
    name: cilium-bgp
spec:
    nodeSelector:
        matchExpressions:
            - key: node-role.kubernetes.io/control-plane
              operator: DoesNotExist
    bgpInstances:
        - name: udm-pro
          localASN: 64513
          peers:
              - name: udm-pro
                peerASN: 64512
                peerAddress: '10.232.0.1'
                peerConfigRef:
                    name: udm-pro-peer
```

#### 2. Peer Config (`CiliumBGPPeerConfig`)

```yaml
apiVersion: cilium.io/v2
kind: CiliumBGPPeerConfig
metadata:
    name: udm-pro-peer
spec:
    timers:
        holdTimeSeconds: 90
        keepAliveTimeSeconds: 30
        connectRetryTimeSeconds: 120
    gracefulRestart:
        enabled: true
        restartTimeSeconds: 120
    transport:
        peerPort: 179
    families:
        - afi: ipv4
          safi: unicast
          advertisements:
              matchLabels:
                  app.kubernetes.io/name: bgp-lb-advertisement
```

#### 3. Advertisements (`CiliumBGPAdvertisement`)

```yaml
apiVersion: cilium.io/v2
kind: CiliumBGPAdvertisement
metadata:
    name: bgp-lb-advertisement
spec:
    advertisements:
        - advertisementType: Service
          selector:
              matchExpressions:
                  - key: io.cilium/global-service
                    operator: DoesNotExist
          service:
              addresses:
                  - LoadBalancerIP
        - advertisementType: PodCIDR
```

#### 4. LoadBalancer IP Pool (`CiliumLoadBalancerIPPool`)

```yaml
apiVersion: cilium.io/v2
kind: CiliumLoadBalancerIPPool
metadata:
    name: bgp-ip-pool
spec:
    blocks:
        - start: '10.234.0.30'
          stop: '10.234.0.39'
```
