---
title: Critical Service High Availability
description: Gap analysis and remediation plan for sustaining single worker node outages across critical cl01tl services
icon: material/shield-check
---

<h1 align="center">Critical Service High Availability</h1>

<figure markdown="span">
  ![Kubernetes](/images/logos/kubernetes.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Targeted high-availability plan to keep core platform and identity services online across worker node reboots and failures on <code>cl01tl</code>.</figcaption>
</figure>

</br>

## Overview & Scope

During rolling upgrades on `cl01tl`, control plane nodes (`talos-n9e-1ca`, `talos-e85-fhl`, `talos-9dl-v0b`) can reboot with zero application downtime because Kubernetes API/etcd and Rook-Ceph monitors already run 3-way active quorum across Raspberry Pi 4 nodes.

Worker nodes (`talos-cp0-5ig`, `talos-v3c-hef`, `talos-ix7-xku`) are where workloads run. Because `cl01tl` runs ~500 pods across 3 worker nodes with a `max-pods: 250` per-node limit and extensive node-pinned `local-path` storage, making **every** application zero-downtime would exhaust pod IP space and disk capacity. Instead, this plan tiers workloads so **critical services survive single-worker reboots and outages**, while Tier-2 apps tolerate brief ~1–2 minute restarts.

```mermaid
flowchart TD
    subgraph Tier1A["Tier 1A: Explicitly Protected Core Services"]
        Gitea["Gitea (Git + Web + Actions)"]
        Argo["Argo CD (GitOps Control Plane)"]
        PocketID["Pocket ID (AlexAuth OIDC SSO)"]
    end

    subgraph Tier1B["Tier 1B: Recommended Critical Additions"]
        DNS["Blocky + PowerDNS (Cluster/LAN DNS)"]
        Harbor["Harbor (Container Registry + Proxy Cache)"]
        Vault["Vaultwarden (Password Manager)"]
        Ntfy["ntfy (Alerting & Notifications)"]
    end

    subgraph Tier0["Tier 0: Required Platform Foundations"]
        Net["Traefik DaemonSet + Cilium + CoreDNS"]
        Ceph["Rook-Ceph (3 OSDs, 3 Mons, 2 MDS)"]
        CNPG["CloudNativePG (3-Instance Postgres + Operator)"]
        Bao["OpenBao (3-Node Raft + Auto-Unseal)"]
        Garage["Garage Tier B (3-Node S3, RF=3)"]
        ESO["External Secrets Operator"]
    end

    Gitea --> Net
    Gitea --> Ceph
    Gitea --> CNPG
    Gitea --> Garage
    Gitea --> PocketID
    Argo --> Net
    Argo --> CNPG
    Argo --> Gitea
    Argo --> PocketID
    PocketID --> Net
    PocketID --> CNPG
    PocketID --> Garage
    DNS --> Net
    DNS --> CNPG
    Harbor --> Net
    Harbor --> CNPG
    Harbor --> Garage
    Vault --> Net
    Vault --> Ceph
    Vault --> CNPG
    Ntfy --> Net
    Ntfy --> CNPG
    CNPG --> Bao
    ESO --> Bao
```

> [!IMPORTANT]
> **Why `talosctl upgrade --drain=true` failed on `cl01tl` (2026-11-23):**
>
> 1. **Pod density cap (`Too many pods`)**: Draining 1 of 3 NUCs pushed `talos-ix7-xku` to 241/250 running pods (273 total), leaving evicted pods `Pending` and causing CPU/startup probe timeouts.
> 2. **CNPG PDB deadlocks**: All 40 CloudNativePG clusters enable `*-primary` `PodDisruptionBudget`s (`minAvailable: 1`, `ALLOWED: 0`) without `nodeMaintenanceWindow` and with `switchoverDelay: 3600`, blocking eviction for up to 1 hour.
> 3. **Static `local-path` Valkey primaries**: Shared `valkey` deploys 2 replicas on node-pinned `local-path` PVCs where `-0` is permanently primary without Sentinel failover. When `talos-cp0-5ig` held `gitea-valkey-0`, `gitea` UI requests returned `500` even with 2/3 Gitea app pods healthy.
>
> Keeping `--drain=false` avoids cluster-wide eviction storms, so this plan closes the remaining HA gaps **without** requiring a full node drain.

---

## Service Tier Classification

| Tier        | Services                                                                                                                                                                                                                                                                                                                                                                                                                                       | Availability Target During Single-Worker Outage / Upgrade                                   |
| :---------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------ |
| **Tier 0**  | [Traefik](../../Applications/cl01tl/traefik.md), [Cilium](../../Applications/cl01tl/cilium.md), [CoreDNS](../../Applications/cl01tl/coredns.md), [Rook-Ceph](../../Applications/cl01tl/rook-ceph.md), [OpenBao](../../Applications/cl01tl/openbao.md), [CloudNativePG](../../Applications/cl01tl/cloudnative-pg.md), [Garage Tier B](../../Applications/cl01tl/garage-b.md), [External Secrets](../../Applications/cl01tl/external-secrets.md) | **Continuous availability** — no loss of routing, storage, secrets, DNS, or DB write quorum |
| **Tier 1A** | Gitea, [Argo CD](../../Applications/cl01tl/argocd.md), [Pocket ID](../../Applications/cl01tl/pocket-id-operator.md)                                                                                                                                                                                                                                                                                                                            | **Continuous (or <5s planned pre-migration)** — Git/CI UI, GitOps, and OIDC logins stay up  |
| **Tier 1B** | [Blocky](../../Applications/cl01tl/blocky.md) (with PowerDNS), [Harbor](../../Applications/cl01tl/harbor.md), [Vaultwarden](../../Applications/cl01tl/vaultwarden.md), [ntfy](../../Applications/cl01tl/ntfy.md)                                                                                                                                                                                                                               | **Recommended HA** — keeps DNS, registry pulls, passwords, and alerts working               |
| **Tier 2**  | Media stack, Home Assistant, general self-hosted apps                                                                                                                                                                                                                                                                                                                                                                                          | **Best-effort** — accepts ~1–2 minute reboot downtime under `--drain=false`                 |

---

## Audit Matrix & Current Gaps

### Tier 0 — Shared Platform Dependencies

| Component                                                             | Current Topology                                                                                                                                        | Survives Unplanned NUC Loss? | Gaps Identified                                                                                                                                                                                                               |
| :-------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------ | :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [**Traefik**](../../Applications/cl01tl/traefik.md)                   | 3-node `DaemonSet`, `externalTrafficPolicy: Cluster`                                                                                                    | **Yes**                      | None — every node runs Traefik and routes around down backends.                                                                                                                                                               |
| [**Cilium**](../../Applications/cl01tl/cilium.md)                     | `DaemonSet` + 2 `cilium-operator` replicas w/ anti-affinity                                                                                             | **Yes**                      | None — BGP/LB and dataplane tolerate node reboots.                                                                                                                                                                            |
| [**CoreDNS**](../../Applications/cl01tl/coredns.md)                   | `replicas: 3`, `lameduck 5s`, `topologySpreadConstraints` (`maxSkew: 1`), `minAvailable: 2` PDB                                                         | **Yes**                      | None — spread across nodes with `minAvailable: 2` PDB and `system-cluster-critical` priority.                                                                                                                                 |
| [**Rook-Ceph**](../../Applications/cl01tl/rook-ceph.md)               | 3 Mons (RPis), 3 OSDs (1/NUC), 2 MGRs (anti-aff), 2 MDS (anti-aff, `minAvailable: 1` PDB), `rbd`/`cephfs` CSI `ctrlplugin` (`2`, anti-aff, PDB)         | **Yes**                      | None for storage/mounts/provisioning — `rook-ceph-operator` & `ceph-csi-controller-manager` remain `replicas: 1` (existing mounts and HA CSI controller plugins continue working uninterrupted during operator host reboots). |
| [**OpenBao**](../../Applications/cl01tl/openbao.md)                   | 3-pod Raft `StatefulSet` on `ceph-block` w/ anti-affinity + `maxUnavailable: 1` PDB; 3 `openbao-unseal` Deployments (anti-aff, `tolerationSeconds: 30`) | **Yes**                      | None — all 3 workers host an `openbao` Raft pod and an `openbao-unseal` controller.                                                                                                                                           |
| [**CloudNativePG**](../../Applications/cl01tl/cloudnative-pg.md)      | 3-instance clusters across all 3 NUCs (`local-path`); `cloudnative-pg` & `plugin-barman-cloud` (`2`, spread, `minAvailable: 1` PDBs)                    | **Yes**                      | None — leader-elected 2-replica operators trigger failovers immediately across reboots; `switchoverDelay: 30` is configured per critical cluster.                                                                             |
| [**Garage Tier B**](../../Applications/cl01tl/garage-b.md)            | 3 storage `StatefulSet`s w/ anti-affinity (`RF=3`, quorum 2/3)                                                                                          | **Yes**                      | Storage layer is HA; `garage-ui` (`replicas: 1`) is non-critical.                                                                                                                                                             |
| [**External Secrets**](../../Applications/cl01tl/external-secrets.md) | Controller `replicas: 3` (spread, `minAvailable: 1` PDB); webhook `replicas: 2` (spread, `minAvailable: 1` PDB); cert-controller `1`                    | **Yes**                      | None — controller and admission webhook stay available across worker reboots (`cert-controller` is periodic only).                                                                                                            |

### Tier 1A — Critical Applications (`gitea`, `argocd`, `pocket-id`)

| Service                                                          | Component & Current Spec                                                                                                                                                                                                          | Survives Worker Outage?             | Gaps Identified                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| :--------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Gitea**                                                        | `gitea` (`replicas: 3`, `ceph-filesystem` RWX), `anubis` (`2`), `gitea-cloudflared` (`2`, anti-aff), `gitea-postgres-cluster` (`3`)                                                                                               | **No**                              | **1. `gitea-valkey` & `gitea-valkey-anubis`** run 2 pods on `local-path` without Sentinel/HAProxy — losing `-0` breaks web sessions (`500`) and Anubis challenge state.<br>**2. Placement & PDBs**: `gitea` (`3`) and `anubis` (`2`) have no anti-affinity/spread or PDB.<br>**3. CephFS MDS**: depends on `rook-ceph-mds` staying split across workers.<br>**4. Non-critical satellites**: `gitea-meilisearch` (`1`, `ceph-block`), `gitea-valkey-renovate` (`2`), `gitea-mcp` (`1`), `buildx-runner-builder0` (`1`), Tailscale proxies (`1`) can degrade without breaking Git/Web/CI. |
| [**Argo CD**](../../Applications/cl01tl/argocd.md)               | `server`, `repo-server`, `applicationset-controller`, `dex-server` (`2`, spread, `minAvailable: 1` PDBs); `application-controller` (`1`, `ha-pre-evict: "true"`); `argocd-valkey` (3 Valkey + 3 Sentinel + 2 HAProxy)             | **Yes**                             | None — replicated components spread with PDBs, `argocd-valkey` uses Sentinel + HAProxy, and `argocd-application-controller` pre-migrates via `node:evict-singletons`. Remaining external deps: `gitea` and `pocket-id`.                                                                                                                                                                                                                                                                                                                                                                 |
| [**Pocket ID**](../../Applications/cl01tl/pocket-id-operator.md) | `pocket-id-instance` (`replicas: 1`, `Recreate`, stateless, `ha-pre-evict: "true"`, tuned 2s probes), `pocket-id-operator` (`2`, PDB), `cloudflared` (`2`, anti-aff, PDB), CNPG (`3`, `switchoverDelay: 30`), `garage-b` (`RF=3`) | **Planned / Partial** _(singleton)_ | **1. Upstream singleton lock**: Pocket ID (`v2.19.3`) and the `PocketIDInstance` CRD enforce `replicas: 1` (`strategy: Recreate`) because concurrent instances conflict on DB/signing locks.<br>**2. Planned upgrades**: Mitigated via `node:evict-singletons` (`homelab.alexlebens.dev/ha-pre-evict: "true"`) + 2s `startupProbe`/`readinessProbe` (~3–5s restart).<br>**3. Unplanned outage**: Under `--drain=false`, OIDC logins still pause ~60–90s while a downed host's `tolerationSeconds: 30` expires and the pod reschedules.                                                  |

### Tier 1B — Recommended Critical Additions

| Service                                                      | Component & Current Spec                                                                                                                                                                          | Survives Worker Outage?             | Gaps Identified                                                                                                                                                                                                                                                                                                                  |
| :----------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :---------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [**Blocky**](../../Applications/cl01tl/blocky.md) & PowerDNS | `blocky` (`3`, spread, `minAvailable: 2` PDB), `powerdns` (`3`, spread, `minAvailable: 2` PDB), CNPG (`3`, `switchoverDelay: 30`), `blocky-valkey` (`2`, `redis.required: false`)                 | **Yes**                             | None — `blocky` and `powerdns` spread across all 3 workers with PDBs, and Blocky falls back to its local in-memory cache during `blocky-valkey` reboots (`redis.required: false`).                                                                                                                                               |
| [**Harbor**](../../Applications/cl01tl/harbor.md)            | `core`/`registry`/`portal`/`jobservice`/`exporter` (`2`, `RollingUpdate`, spread, `minAvailable: 1` PDBs), CNPG (`3`, `switchoverDelay: 30`), `harbor-valkey` (3 Valkey + 3 Sentinel + 2 HAProxy) | **Yes**                             | None — core Deployments spread with PDBs and `RollingUpdate`, `harbor-valkey` uses Sentinel + HAProxy. `harbor-trivy` (`1`, `ceph-block`) remains non-blocking for pulls/pushes.                                                                                                                                                 |
| [**Vaultwarden**](../../Applications/cl01tl/vaultwarden.md)  | `vaultwarden` (`1`, `ceph-block` RWO, `ha-pre-evict: "true"`, `tolerationSeconds: 30`, 2s probes), CNPG (`3`, `switchoverDelay: 30`), `cloudflared` (`2`, anti-aff, PDB)                          | **Planned / Partial** _(singleton)_ | **1. Upstream singleton**: Single-instance design on `ceph-block` RWO.<br>**2. Planned upgrades**: Mitigated via `node:evict-singletons` (`ha-pre-evict: "true"`) + 2s probes (~15–20s RWO reattach).<br>**3. Unplanned outage**: `tolerationSeconds: 30` triggers reschedule after 30s if a node drops unexpectedly.            |
| [**ntfy**](../../Applications/cl01tl/ntfy.md)                | `ntfy` (`1`, `Recreate`, stateless, `ha-pre-evict: "true"`, `tolerationSeconds: 30`, 2s probes), CNPG (`3`, `switchoverDelay: 30`), `cloudflared` (`2`, anti-aff, PDB)                            | **Planned / Partial** _(singleton)_ | **1. Upstream singleton**: Single-instance deployment (stateless, Postgres + Garage S3).<br>**2. Planned upgrades**: Mitigated via `node:evict-singletons` (`ha-pre-evict: "true"`) + 2s probes (~3–5s restart).<br>**3. Unplanned outage**: `tolerationSeconds: 30` triggers reschedule after 30s if a node drops unexpectedly. |

---

## Phased Remediation Plan

### Phase 1 — Placement, Anti-Affinity, Operator HA & PDBs

Phase 1 eliminates accidental co-location and single-replica platform bottlenecks without adding stateful storage overhead.

1. **Rook-Ceph MDS Anti-Affinity & CSI HA** (`infrastructure/clusters/cl01tl/helm/rook-ceph/values.yaml` — **implemented**):

    - `rook-ceph-cluster.cephFileSystems.ceph-filesystem.spec.metadataServer.placement.podAntiAffinity` is configured so `rook-ceph-mds-ceph-filesystem-a` and `-b` never land on the same worker.
    - `ceph-csi-drivers` `rbd` and `cephfs` `controllerPlugin`s are scaled to `replicas: 2` with `podAntiAffinity` and `minAvailable: 1` `PodDisruptionBudget`s so volume provisioning and attachments do not stall if a CSI host reboots.

    ```yaml
    ceph-csi-drivers:
        operatorConfig:
            driverSpecDefaults:
                controllerPlugin:
                    replicas: 2
        drivers:
            rbd:
                controllerPlugin:
                    replicas: 2
                    affinity:
                        podAntiAffinity: ...
            cephfs:
                controllerPlugin:
                    replicas: 2
                    affinity:
                        podAntiAffinity: ...

    rook-ceph-cluster:
        cephFileSystems:
            - name: ceph-filesystem
              spec:
                  metadataServer:
                      activeCount: 1
                      activeStandby: true
                      placement:
                          podAntiAffinity:
                              requiredDuringSchedulingIgnoredDuringExecution:
                                  - labelSelector:
                                        matchExpressions:
                                            - key: app
                                              operator: In
                                              values:
                                                  - rook-ceph-mds
                                    topologyKey: kubernetes.io/hostname
    ```

2. **Spread `openbao-unseal` Pods Across All 3 Workers** (`infrastructure/clusters/cl01tl/helm/openbao/values.yaml` — **implemented**):

    - Added `app.kubernetes.io/component: unseal`, required `podAntiAffinity` across `kubernetes.io/hostname`, and `tolerationSeconds: 30` under `unseal.defaultPodOptions` so `unseal-1`, `unseal-2`, and `unseal-3` spread 1-per-worker.

3. **CloudNativePG Operator HA & Fast Switchovers** (`infrastructure/clusters/cl01tl/helm/cloudnative-pg/values.yaml` — **implemented**):

    - Set `replicaCount: 2` with `topologySpreadConstraints` (`maxSkew: 1`, `DoNotSchedule`), leader election, and `minAvailable: 1` `PodDisruptionBudget`s on both `cloudnative-pg` and `plugin-barman-cloud` so failovers and WAL/backup operations continue immediately even if an operator worker reboots.
    - Set `cluster.switchoverDelay: 30` per critical cluster (`pocket-id-operator`, `blocky`/`powerdns`, `harbor`, `vaultwarden`, `ntfy`; `gitea` remaining) so planned switchovers do not block on idle client connections.

4. **Spread & PDBs for Stateless Replicated Workloads**:

    - Add `topologySpreadConstraints` (`maxSkew: 1`, `topologyKey: kubernetes.io/hostname`, `whenUnsatisfiable: DoNotSchedule` or `ScheduleAnyway`) and `PodDisruptionBudget` (`minAvailable: 1`) across:
        - `coredns` (`replicas: 3`, `minAvailable: 2` — **implemented**)
        - `gitea` (`replicas: 3`, `minAvailable: 2`) & `anubis` (`replicas: 2`, `minAvailable: 1`)
        - `argocd` (`server`, `repo-server`, `applicationset-controller`, `dex-server` — `topologySpreadConstraints` + `minAvailable: 1` PDBs — **implemented**)
        - `blocky` & `powerdns` (`replicas: 3`, `minAvailable: 2` — **implemented**)
        - `harbor` (`core`, `registry`, `portal`, `jobservice`, `exporter` — `topologySpreadConstraints` + `RollingUpdate` + existing PDBs — **implemented**)
        - `external-secrets` (`webhook` `replicaCount: 2` + spread + `minAvailable: 1` PDB; spread added to main controller — **implemented**)

### Phase 2 — Opt-In Valkey HA (`Sentinel + HAProxy`) for Critical Apps Only

The shared [valkey](../../Helm%20Charts/valkey.md) chart (`helm-charts/charts/valkey`) wraps upstream `valkey-io/valkey-helm` `1.0.0`, which already includes production **Valkey Sentinel** and **HAProxy** support (currently disabled by default in `helm-charts/charts/valkey/values.yaml`).

> [!TIP]
> **Keep HA opt-in per app** rather than enabling it globally in the base `valkey` chart:
>
> - Enabling Sentinel (3 pods) + HAProxy (2 pods) + 3rd Valkey replica adds **+6 pods per Valkey cluster** (from 2 to 8 pods).
> - Enabling it only on the **4 critical Valkey clusters** (`argocd-valkey` and `harbor-valkey` **implemented**, plus remaining `gitea-valkey`, `gitea-valkey-anubis`) adds **+24 pods cluster-wide** (~8 pods per worker), whereas enabling it across all ~20 Valkey instances would add ~120 pods and trigger `max-pods: 250` pressure again. (`blocky-valkey` stays lightweight at 2 pods because Blocky uses `redis.required: false` and falls back to its local in-memory cache.)

For each of the remaining critical Valkey instances, override the subchart values in the app's `values.yaml` (and update client connection URLs if needed so apps point at the HAProxy service on port `6379` rather than a static pod, or configure `service` routing via HAProxy):

```yaml
valkey:
    valkey:
        replica:
            enabled: true
            replicas: 3
        sentinel:
            enabled: true
            replicas: 3
            quorum: 2
            preStopFailover: true
        haproxy:
            enabled: true
            replicas: 2
        affinity:
            podAntiAffinity:
                requiredDuringSchedulingIgnoredDuringExecution:
                    - labelSelector:
                          matchLabels:
                              app.kubernetes.io/component: valkey
                      topologyKey: kubernetes.io/hostname
```

_(Note: verify `valkey-helm` service naming when `haproxy.enabled: true` — by default HAProxy exposes a separate `-haproxy` Service unless mapped over the main service, so update `CONN_STR` / `externalRedis.host` in Gitea (already updated in Argo CD and Harbor), or add a wrapper helper in `helm-charts/charts/valkey`.)_

### Phase 3 — Selective Pre-Migration Before Planned Worker Upgrades

Even after Phases 1 and 2, three critical workloads remain single-replica by architecture or choice:

- **`pocket-id-instance`** (stateless `Recreate`, `replicas: 1` due to upstream Pocket ID locking — **implemented**: labeled `homelab.alexlebens.dev/ha-pre-evict: "true"` with 2s `startupProbe`/`readinessProbe` and `switchoverDelay: 30` on CNPG)
- **`argocd-application-controller`** (`StatefulSet`, `replicas: 1`, no PVC — **implemented**: labeled `homelab.alexlebens.dev/ha-pre-evict: "true"`)
- **`vaultwarden`** (`Deployment`, `replicas: 1` on `ceph-block` RWO — **implemented**: labeled `homelab.alexlebens.dev/ha-pre-evict: "true"` with `tolerationSeconds: 30`, 2s probes, `cloudflared` PDB, and `switchoverDelay: 30` on CNPG) and **`ntfy`** (`Deployment`, `replicas: 1`, `Recreate`, no PVC — **implemented**: labeled `homelab.alexlebens.dev/ha-pre-evict: "true"` with `tolerationSeconds: 30`, 2s readiness/startup probes, `cloudflared` PDB, and `switchoverDelay: 30` on CNPG)

Because `talosctl upgrade --drain=false` shuts down the worker cleanly without rescheduling these singletons beforehand, they wait for `tolerationSeconds` (`30s` on Pocket ID, `300s` default on others) or the full ~60–90s node reboot before Kubernetes moves them.

Add a lightweight pre-upgrade step in `talos-config` (implemented via `mise run node:promote-primaries` and `mise run node:evict-singletons`, invoked automatically by `node:upgrade` and `node:reboot` on workers) that leaves Tier-2 pods untouched while smoothly moving only critical singletons and CNPG primaries off the target worker:

1. **Promote critical CNPG primaries off the target worker**:
    - For `gitea-postgres-cluster`, `pocket-id-operator-postgres-cluster`, `powerdns-postgres-cluster`, `harbor-postgres-cluster`, `vaultwarden-postgres-cluster`, and `ntfy-postgres-cluster`, if `status.currentPrimary` runs on `<worker>`, promote a healthy replica on another worker (`kubectl cnpg promote`) before rebooting.
2. **Pre-evict critical singletons onto healthy workers**:
    - Temporarily cordon `<worker>`, delete only the critical singleton pods labeled `homelab.alexlebens.dev/ha-pre-evict=true` currently scheduled on `<worker>` (active on all 4 critical singletons: `pocket-id-instance`, `argocd-application-controller`, `vaultwarden`, and `ntfy`), wait for each to become `Running`+`Ready` on another worker, and **uncordon `<worker>` immediately** before running `talosctl upgrade --drain=false --wait` or `talosctl reboot`.
    - This drops planned outage on `pocket-id-instance` and `ntfy` from ~70–90s down to a ~3–5s restart, avoids `Too many pods`, and leaves all Tier-2 apps undisturbed until the actual reboot.

### Phase 4 — Longer-Term Capacity & Upstream Improvements

1. **Add a 4th NUC worker node**:
    - With ~500 pods across the cluster and Cilium's `/24` per-node pod CIDR (`max-pods: 250`), 3 workers cannot absorb a full node drain (`500 / 2 = 250`, leaving zero headroom).
    - Adding a 4th worker drops normal density to ~125 pods/node (~167 pods/node during `N-1` maintenance), allowing `talosctl upgrade --drain=true` to work safely alongside CNPG's `nodeMaintenanceWindow` (`inProgress: true`, `reusePVC: true` with ArgoCD `ignoreDifferences`).
2. **Watch upstream Pocket ID multi-replica support**:
    - Because Pocket ID already externalizes DB state to CloudNativePG and assets to Garage S3, adding `replicas: 2` + a PDB becomes a trivial values change as soon as upstream Pocket ID and `pocket-id-operator` support active-active multi-instance locking.

---

## Verification Checklist

After implementing Phases 1–3, verify resilience before and during a planned worker reboot:

1. **Confirm worker spread (no single-node stacking)**:

    ```bash
    for ns in kube-system rook-ceph openbao external-secrets gitea argocd pocket-id-operator blocky harbor; do
      echo "=== $ns ==="
      kubectl -n "$ns" get pods -o wide --no-headers | awk '{print $1, $7}' | sort
    done
    ```

2. **Verify Valkey Sentinel topology & failover** on one critical instance (e.g., `gitea-valkey`):

    ```bash
    kubectl -n gitea exec gitea-valkey-sentinel-0 -- valkey-cli -p 26379 SENTINEL masters
    ```

3. **Test single-worker reboot under load**:
    - Watch synthetic uptime probes (`blackbox` / `ServiceMonitor`) for `gitea.alexlebens.dev`, `argocd.alexlebens.dev`, `auth.alexlebens.dev`, `harbor.alexlebens.dev`, and LAN DNS (`blocky`) while upgrading or rebooting a worker using the Phase 3 pre-migration sequence.
    - Confirm `gitea`, `argocd`, `blocky`, and `harbor` sustain **zero errors** across the reboot and `pocket-id` recovers within seconds of pre-eviction.
