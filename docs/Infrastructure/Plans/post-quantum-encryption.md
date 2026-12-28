---
title: Post-Quantum Encryption Transition
description: Homelab encryption inventory and phased implementation plan for transitioning TLS, cluster networking, secrets, and personal tooling to post-quantum cryptography
icon: material/shield-lock-outline
---

<h1 align="center">Post-Quantum Encryption Transition</h1>

<figure markdown="span">
  ![OpenBao](/images/logos/openbao.webp){ width="250" loading=lazy .no-image-shadow }
  <figcaption>Phased roadmap for auditing homelab encryption layers and enabling post-quantum key exchange and quantum-resistant transport across <code>cl01tl</code>, VPNs, and local tooling.</figcaption>
</figure>

</br>

## Overview

- **Tracking:** [INF-120](https://kaneo.alexlebens.dev/homelab/task/INF-120/post-quantum-encryption-transition) (Kaneo)

Transitioning to post-quantum cryptography (PQC) prioritizes protecting **key exchange** today against _harvest-now, decrypt-later_ attacks using NIST-standardized hybrid algorithms (`X25519MLKEM768` / `mlkem768x25519-sha256`). Symmetric encryption at rest and in transit (AES-256-GCM, ChaCha20-Poly1305) is already considered quantum-resistant, and authentication signatures (TLS certificates, SSH/Git signing keys) are not vulnerable to offline retroactive decryption.

This plan is split into two parts:

1. **Encryption Inventory** — a complete overview of where encryption is used across `cl01tl`, networking, storage, and local tooling, along with its current PQC status.
2. **Recommended Implementation Steps** — prioritized actions, verification commands, and official implementation guides for [Traefik](../../Applications/cl01tl/traefik.md), [Cilium](../../Applications/cl01tl/cilium.md), [OpenBao](../../Applications/cl01tl/openbao.md), and local tooling.

```mermaid
flowchart TD
    Client["Client / Browser / SSH<br/>(X25519MLKEM768 / mlkem768x25519-sha256)"] -->|"Public HTTPS (TLS 1.3)"| Edge["Cloudflare / Traefik v3.8.0<br/>(Hybrid PQ KEX Default)"]
    Client -->|"Mesh VPN"| TS["Tailscale v1.106+<br/>(Hybrid PQ: ML-KEM-768 + X25519)"]
    Edge -->|"In-Cluster Traffic"| Cilium["Cilium 1.20.5<br/>(WireGuard ChaCha20-Poly1305)"]
    TS -->|"Ingress / Node Access"| Cilium
    Cilium -->|"Secrets & Raft"| Bao["OpenBao 2.7.3<br/>(Storage: AES-256-GCM; Listener: HTTP -> Target: TLS 1.3)"]
    Cilium -->|"Backups & Disks"| Storage["Talos LUKS2 / VolSync / Backrest<br/>(Symmetric AES-256 / ChaCha20-Poly1305)"]
```

---

## Part 1: Overview of Where Encryption Is Used

| Layer                        | Component                                                                                           | Current Version / Config                               | Mechanism                                                         | Current PQC Status                                                                                                                                          |
| :--------------------------- | :-------------------------------------------------------------------------------------------------- | :----------------------------------------------------- | :---------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ingress TLS**              | [Traefik](../../Applications/cl01tl/traefik.md)                                                     | `v3.8.0` (no custom `TLSOption`)                       | Go `crypto/tls` TLS 1.3 (`X25519MLKEM768` default)                | **Hybrid PQ Active** — verify & pin `minVersion: VersionTLS13`                                                                                              |
| **Edge / DNS Proxy**         | Cloudflare                                                                                          | Managed edge + origin TLS                              | `X25519MLKEM768` on edge and origin                               | **Hybrid PQ Active**                                                                                                                                        |
| **Certificates (PKI)**       | [cert-manager](../../Applications/cl01tl/cert-manager.md)                                           | `v1.21.3` (Let's Encrypt)                              | ECDSA / RSA leaf certificates                                     | **No Action Needed** — auth signatures aren't vulnerable to HNDL                                                                                            |
| **Pod-to-Pod Network**       | [Cilium](../../Applications/cl01tl/cilium.md)                                                       | `1.20.5` (`encryption.type: wireguard`)                | WireGuard (`ChaCha20-Poly1305` / `Curve25519`)                    | **WireGuard Target** — IPsec hit `hostNetwork` XFRM MTU drops on Talos; use WireGuard (`nodeEncryption: false`) until Cilium adds PQ WireGuard or `ztunnel` |
| **Mesh VPN**                 | [Tailscale](../../Applications/cl01tl/tailscale-operator.md)                                        | `v1.106.3` (`cl01tl`) / `v1.106.4` (local)             | WireGuard + `ML-KEM-768` hybrid handshake (`v1.106+`)             | **Hybrid PQ Active** — verify `hybrid-pq` handshakes via `tailscale status --verbose` and keep remaining host clients updated to `v1.106+`                  |
| **Secrets Engine**           | [OpenBao](../../Applications/cl01tl/openbao.md)                                                     | `2.7.3` (`tls_disable = 1`)                            | AES-256-GCM at rest; HTTP internally                              | **At-Rest PQ-Safe / In-Transit Unencrypted** — enable internal TLS                                                                                          |
| **Node OS & etcd**           | [Talos Linux](../../Applications/cl01tl/talos.md)                                                   | Talos `v1alpha1`                                       | LUKS2 (`AES-XTS-256`), etcd AES-256, Go TLS API                   | **PQ-Safe** — symmetric at rest; keep Talos updated for Go PQ TLS                                                                                           |
| **Backups**                  | [VolSync](../../Applications/cl01tl/volsync.md) & [Backrest](../../Applications/cl01tl/backrest.md) | Restic / Kopia                                         | AES-256 / ChaCha20-Poly1305                                       | **PQ-Safe** — ensure 256-bit random repository passphrases                                                                                                  |
| **Remote Shell (KEX)**       | OpenSSH (local workstation)                                                                         | `OpenSSH_10.5p1`                                       | `mlkem768x25519-sha256` default KEX                               | **Hybrid PQ Active** — verify remote hosts run OpenSSH 9.9+; upgrade to 10.6+ for standardized PQ keys                                                      |
| **SSH User Keys**            | Local `~/.ssh` keypairs                                                                             | 3× `ecdsa-sha2-nistp521` (passphrase + macOS Keychain) | Asymmetric auth + `id_ecdsa_521_host-cert.pub`                    | **Hardened** — rotated off RSA-3072 / ECC-256; wait on OpenSSH 10.6+ / forge support for `mldsa44-ed25519`                                                  |
| **File / Secret Encryption** | `age` (local workstation)                                                                           | `v1.3.2`                                               | Native `X25519` (default) or hybrid `ML-KEM-768 + X25519` (`-pq`) | **Opt-In Available** — generate new `age1pq1...` keys with `age-keygen -pq`                                                                                 |
| **Git / SSH Signing**        | GitHub & Gitea `ed25519` keys                                                                       | Standard Ed25519                                       | Asymmetric signatures                                             | **Wait on Ecosystem** — keep Ed25519 until GitHub/Gitea (`x/crypto/ssh`) accept `ssh-mldsa44-ed25519`                                                       |

> [!NOTE]
> **Cilium WireGuard vs. Tailscale `v1.106+`:** Standard WireGuard fixes its handshake to classical Curve25519 ECDH, which is why Cilium's **IPsec** mode (symmetric `AES-256-GCM`) is used for quantum-resistant pod-to-pod traffic on `cl01tl`. Tailscale `v1.106+` layers an ephemeral `ML-KEM-768 + X25519` hybrid key agreement on top of WireGuard automatically whenever both peers run `v1.106+` (falling back to classical WireGuard for older peers).

---

## Part 2: Recommended Implementation Steps

### Step 1: Verify & Harden Traefik Ingress TLS (Quick Win)

Traefik `v3.8.0` negotiates `X25519MLKEM768` automatically over TLS 1.3, but adding an explicit default `TLSOption` prevents accidental TLS 1.2 downgrades and documents the intended curve priority.

1. **Verify current negotiation** from a client with OpenSSL 3.5+ (or a recent `curl` / browser DevTools Security tab):

    ```bash
    openssl s_client -connect docs.alexlebens.dev:443 -groups X25519MLKEM768 </dev/null 2>/dev/null \
      | grep -iE "Protocol|Temp Key|group|Peer signature"
    ```

2. **Add a default `TLSOption`** via `traefik.tlsOptions.default` in `infrastructure/clusters/cl01tl/helm/traefik/values.yaml` (rendered by the upstream Traefik Helm chart as the `default` `TLSOption` in namespace `traefik`):

    ```yaml
    traefik:
        tlsOptions:
            default:
                minVersion: VersionTLS13
                curvePreferences:
                    - X25519MLKEM768
                    - CurveP384
    ```

    > [!WARNING]
    > Never define `curvePreferences` without listing `X25519MLKEM768` — omitting it overrides Go's defaults and disables post-quantum key exchange. Also verify any legacy IoT/LAN clients that require TLS 1.2 before enforcing `VersionTLS13` globally (create a separate `tls12` `TLSOption` for exceptions if needed).

3. **Official Reference:** [Traefik HTTPS & TLS Options](https://doc.traefik.io/traefik/https/tls/)

---

### Step 2: Enable Cilium WireGuard Transparent Encryption on `cl01tl`

> [!NOTE]
> **Why WireGuard instead of IPsec on `cl01tl`:** Testing Cilium IPsec on Talos (`autoDirectNodeRoutes` + `1500` NIC MTU) hit `XfrmOutStateModeError` drops on `hostNetwork` pods (Ceph CSI, `kube-apiserver`) and `kubeprism` (`127.0.0.1:7445`) restart stalls from stale kernel XFRM state. Cilium WireGuard (`cilium_wg0`, `nodeEncryption: false`) avoids Linux XFRM completely, auto-manages tunnel MTU and per-node keys via `CiliumNode`, and can upgrade to PQ key exchange once Cilium/WireGuard adds it (or via `encryption.type: ztunnel`).

1. **Enable WireGuard in `infrastructure/clusters/cl01tl/helm/cilium/values.yaml`:**

    ```yaml
    cilium:
        encryption:
            enabled: true
            type: wireguard
            nodeEncryption: false
    ```

2. **Verify encryption status** after ArgoCD sync:

    ```bash
    kubectl -n kube-system exec ds/cilium -c cilium-agent -- cilium-dbg encrypt status
    ```

    Confirm `Encryption: Wireguard` and `Interface: cilium_wg0`.

3. **Official References:**
    - [Cilium Transparent Encryption Overview](https://docs.cilium.io/en/stable/security/network/encryption/)
    - [Cilium WireGuard Transparent Encryption](https://docs.cilium.io/en/stable/security/network/encryption-wireguard/)
    - [Cilium IPsec Transparent Encryption](https://docs.cilium.io/en/stable/security/network/encryption-ipsec/) _(for comparison)_

---

### Step 3: Enable Internal TLS on OpenBao HA Raft Listeners

OpenBao's storage backend already uses quantum-resistant AES-256-GCM, but its cluster-internal listener currently sets `tls_disable = 1`. Enabling TLS on the TCP listener upgrades internal API and Raft peer traffic to Go's TLS 1.3 stack (`X25519MLKEM768` by default).

1. **Issue an internal certificate via [cert-manager](../../Applications/cl01tl/cert-manager.md):**
    - Create a `Certificate` resource in namespace `openbao` covering `openbao.openbao.svc`, `openbao.openbao.svc.cluster.local`, `openbao-internal`, and `*.openbao-internal` (for Raft peer SANs), backed by an internal CA `ClusterIssuer`.
2. **Mount the TLS secret and update the TCP listener** in `infrastructure/clusters/cl01tl/helm/openbao/values.yaml`:

    ```hcl
    listener "tcp" {
      tls_disable              = 0
      address                  = "[::]:8200"
      cluster_address          = "[::]:8201"
      tls_cert_file            = "/openbao/userconfig/openbao-tls/tls.crt"
      tls_key_file             = "/openbao/userconfig/openbao-tls/tls.key"
      tls_client_ca_file       = "/openbao/userconfig/openbao-tls/ca.crt"
      tls_min_version          = "tls13"
      tls_auto_reload          = true
      tls_auto_reload_interval = "30s"
    }
    ```

    - Update `api_addr` and `cluster_addr` to `https://`, and configure `leader_ca_cert_file` in each `retry_join` stanza inside `storage "raft"`.
    - Update downstream consumers (`ExternalSecrets` `ClusterSecretStore`, `openbao-unseal`, `openbao-snapshot-agent`, and Traefik `ServersTransport`) to connect over `https://` and trust the internal CA bundle.

3. **Official References:**
    - [OpenBao TCP Listener Configuration (`tls_*` & `tls_auto_reload`)](https://openbao.org/docs/configuration/listener/tcp/)
    - [OpenBao Helm HA Raft with TLS Example](https://openbao.org/docs/platform/k8s/helm/examples/ha-tls/)
    - [OpenBao Helm Standalone TLS Example](https://openbao.org/docs/platform/k8s/helm/examples/standalone-tls/)
    - [OpenBao Integrated Storage (Raft) Configuration](https://openbao.org/docs/configuration/storage/raft/)

---

### Step 4: Harden & Rotate SSH Keys and KEX

#### Current Workstation SSH Key Inventory

| Key                                 | Algorithm                | Targets / Usage                                                                         | At-Rest Encryption          | Rotation Target                                                                |
| :---------------------------------- | :----------------------- | :-------------------------------------------------------------------------------------- | :-------------------------- | :----------------------------------------------------------------------------- |
| `id_ecdsa_521_github`               | ECDSA P-521 (`nistp521`) | `github.com`                                                                            | Passphrase + macOS Keychain | Keep `nistp521` until GitHub supports `ssh-mldsa44-ed25519`                    |
| `id_ecdsa_521_gitea`                | ECDSA P-521 (`nistp521`) | `gitea.alexlebens.dev`                                                                  | Passphrase + macOS Keychain | Keep `nistp521` until Gitea / Go `x/crypto/ssh` supports `ssh-mldsa44-ed25519` |
| `id_ecdsa_521_host` (+ `-cert.pub`) | ECDSA P-521 (`nistp521`) | `ps02sn`, `ps08rp`, `ps09rp`, `pd05wd`, `ps10rp`                                        | Passphrase + macOS Keychain | Rotate to `mldsa44-ed25519` once hosts reach OpenSSH 10.6+                     |
| _(Archived in `~/.ssh/old-keys/`)_  | RSA-3072 / Ed25519       | `id_rsa_host`, `id_rsa_vault` (OpenBao CA backup), `id_ed25519_*`, `id_gitea_periphery` | Retired                     | Replaced by `id_ecdsa_521_*` (no ECC ≤ 256-bit in active use)                  |

#### Homelab Host OpenSSH & PQ Readiness

| Host     | Remote OpenSSH Version        | Active KEX (with macOS Override) | `mldsa44-ed25519` Ready? | Upgrade Path                                                                                  |
| :------- | :---------------------------- | :------------------------------- | :----------------------- | :-------------------------------------------------------------------------------------------- |
| `pikvm`  | `OpenSSH_10.3` (Arch / PiKVM) | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Run `pikvm-update` once Arch/PiKVM ships OpenSSH 10.6+ (likely first host ready)              |
| `pd05wd` | `OpenSSH_10.2p1` (Ubuntu)     | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Keep `apt` updated; upgrade to next Ubuntu release / OpenSSH 10.6+ when available             |
| `unifi`  | `OpenSSH_10.0p2` (Debian 13)  | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Managed via UniFi OS firmware updates                                                         |
| `ps08rp` | `OpenSSH_10.0p2` (Debian 13)  | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Upgraded to Debian 13 (Trixie); watch for Debian 14 / backports for OpenSSH `10.6+`           |
| `ps09rp` | `OpenSSH_10.0p2` (Debian 13)  | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Upgraded to Debian 13 (Trixie); watch for Debian 14 / backports for OpenSSH `10.6+`           |
| `ps10rp` | `OpenSSH_10.0p2` (Debian 13)  | `mlkem768x25519-sha256`          | **No** (needs 10.6+)     | Upgraded to Debian 13 (Trixie); watch for Debian 14 / backports for OpenSSH `10.6+`           |
| `ps02sn` | `OpenSSH_8.2` (Synology DSM)  | `curve25519-sha256` (classical)  | **No** (needs 10.6+)     | Blocked on Synology DSM OpenSSH updates; keep SSH restricted to LAN/Tailscale and use Ed25519 |

1. **Override macOS's classical KEX preference in `~/.ssh/config`:**

    > [!WARNING]
    > macOS ships `/etc/ssh/crypto/apple.conf` with `KexAlgorithms ^ecdh-sha2-nistp256`, which prepends classical `ecdh-sha2-nistp256` ahead of OpenSSH's post-quantum defaults and silently downgrades PQ-capable hosts (`pikvm`, `pd05wd`, `unifi`, `ps08rp`, `ps09rp`).

    Prepend hybrid PQ algorithms in `~/.ssh/config` using `^` (this preserves classical fallback so older hosts like `ps02sn` continue working without breakage):

    ```sshconfig
    Host *
      KexAlgorithms ^mlkem768x25519-sha256,sntrup761x25519-sha512,sntrup761x25519-sha512@openssh.com
    ```

    Verify negotiated KEX per host:

    ```bash
    ssh -vv <host> 2>&1 | grep "kex: algorithm"
    ```

2. **Audit SSH key usage before rotating or retiring keys:**
    - Map where each key is referenced across remote `~/.ssh/authorized_keys`, GitHub, Gitea, Renovate config, Gitea Actions periphery, and Vault / OpenBao (`id_rsa_vault`, `id_rsa_host-cert.pub`) so no automation or host access breaks during rotation.

3. **Upgrade homelab hosts to support PQ KEX (`mlkem768x25519-sha256`) and `mldsa44-ed25519`:**
    - **Debian 13 hosts (`ps08rp`, `ps09rp`, `ps10rp`):** All three Raspberry Pi hosts are now upgraded to **Debian 13 (Trixie)** (`OpenSSH_10.0p2`, `mlkem768x25519-sha256`); watch for Debian 14 / backports for OpenSSH `10.6+` (`mldsa44-ed25519`).
    - **Ubuntu (`pd05wd`) & Arch/PiKVM (`pikvm`):** Already negotiate `mlkem768x25519-sha256`. Keep `apt` / `pikvm-update` current; `pikvm` (Arch-based) will likely receive OpenSSH `10.6+` first.
    - **UniFi (`unifi`):** Already negotiates `mlkem768x25519-sha256` on Debian 13 (`OpenSSH_10.0p2`); follow standard UniFi OS firmware updates.
    - **Synology DSM (`ps02sn`):** Ships `OpenSSH_8.2` with no PQ KEX or `mldsa44-ed25519`. Because Synology lags behind upstream OpenSSH, keep SSH bound to LAN/Tailscale only, migrate its auth key from RSA-3072 to Ed25519, and re-check after major DSM updates.

4. **Add passphrase encryption at rest** to interactive private keys (all active workstation keys currently use `cipher=none`, `kdf=none`):

    ```bash
    ssh-keygen -p -f ~/.ssh/<key>
    ```

    Enable macOS Keychain integration in `~/.ssh/config` so passphrases unlock seamlessly:

    ```sshconfig
    Host *
      AddKeysToAgent yes
      UseKeychain yes
    ```

5. **Migrate legacy RSA-3072 keys on hosts not yet running OpenSSH 10.6+** (all 7 hosts today):
    - Replace `id_rsa_host` / `id_rsa_vault` with standard `ed25519` (`ssh-keygen -t ed25519`) as a clean interim step where `mldsa44-ed25519` is not yet accepted.
    - Because `id_rsa_host` is paired with an SSH certificate (`id_rsa_host-cert.pub`), verify whether the SSH CA (Vault / OpenBao) supports signing `ed25519` or `mldsa44-ed25519` keys before retiring the RSA cert.

6. **Rotate supported hosts to hybrid post-quantum keys (`mldsa44-ed25519`) once OpenSSH 10.6+ is available:**

    > [!IMPORTANT]
    > **Upgrade to OpenSSH 10.6+ before generating PQ user keys.** Local `OpenSSH_10.5p1` uses the experimental `ssh-mldsa44-ed25519@openssh.com` key format. OpenSSH 10.6 standardized this to `ssh-mldsa44-ed25519` (without the `@openssh.com` suffix), and keys created on 10.5 must be regenerated for 10.6+. Both client and server must run OpenSSH 10.6+.
    1. **Verify `ssh-mldsa44-ed25519` support** on the workstation (e.g., via `brew install openssh` if macOS still ships 10.5p1) and each target host:

        ```bash
        ssh -V
        ssh <host> 'ssh -Q key | grep mldsa'
        ```

        Confirm `ssh-mldsa44-ed25519` (without `@openssh.com`) is listed on both sides.

    2. **Generate the new hybrid PQ key** (set a strong passphrase when prompted):

        ```bash
        ssh-keygen -t mldsa44-ed25519 -f ~/.ssh/id_mldsa44_ed25519_host -C "alexanderlebens@gmail.com"
        ```

    3. **Deploy the new public key alongside the existing key** (never remove the old key before verifying login):

        ```bash
        ssh-copy-id -i ~/.ssh/id_mldsa44_ed25519_host.pub <host>
        ```

    4. **Update `~/.ssh/config`** to point `IdentityFile` for each upgraded host to `~/.ssh/id_mldsa44_ed25519_host`, then verify both PQ KEX and PQ key authentication:

        ```bash
        ssh -v <host> 2>&1 | grep -E 'kex: algorithm|Server accepts key'
        ```

    5. **Retire old keys:** Once verified, remove the old public key line from `~/.ssh/authorized_keys` on the remote host and archive the retired local keypair into `~/.ssh/old-keys/`.

---

### Step 5: Harden Local Secret Encryption (`age`) & Backups

1. **Generate a hybrid post-quantum `age` identity** (`age` `v1.3.2` supports native ML-KEM-768 + X25519):

    ```bash
    age-keygen -pq -o ~/.config/age/pq-key.txt
    ```

    Use the resulting `age1pq1...` recipient for any newly encrypted files or secret archives.

    !!! note "Workstation Status"

        Generated `~/.config/age/pq-key.txt` (`age` `v1.4.0`, `age1pq1...` hybrid ML-KEM-768 + X25519 recipient) and used it to encrypt the OpenBao SSH CA key backup on disk (`~/.ssh/id_rsa_vault.tar.gz.age`).

2. **Audit backup passphrases:** Verify Restic/Kopia repository passphrases used by [VolSync](../../Applications/cl01tl/volsync.md) and [Backrest](../../Applications/cl01tl/backrest.md) have at least 256 bits of entropy (e.g., 32+ random bytes / 43+ base64 characters).

    !!! note "Audit & Rotation Completed"

        - **Backrest (`backrest/config.json`)**: Verified both repositories meet or exceed 256-bit entropy (`backblaze` at 64-char hex / 256 bits; `ps10rp-garage` at 48-char mixed / ~315 bits).
        - **VolSync (`186` secrets across `ps02sn`, `ps10rp`, `cs01bb`)**: Audited at 128-bit (32-char hex) and rotated all 179 initialized Restic repositories to 256-bit (64-char hex) via `restic key add` → OpenBao (`volsync/restic/{ps02sn,ps10rp,cs01bb}`) → `tofu-buckets-apply` → ESO sync → `restic key remove`, verifying snapshot reads across all 179 repositories with zero data loss (the remaining 7 empty/uninitialized PVCs will initialize directly with 256-bit keys).

---

## Rollout Order & Verification Checklist

- [x] Override `/etc/ssh/crypto/apple.conf` in `~/.ssh/config` (`KexAlgorithms ^mlkem768x25519-sha256,sntrup761x25519-sha512,sntrup761x25519-sha512@openssh.com`) and verify PQ KEX across `pikvm`, `pd05wd`, `unifi`, `ps08rp`, `ps09rp`, and `ps10rp` (with classical fallback intact for `ps02sn`).
- [x] Upgrade local and host Tailscale clients to `v1.106+` (matching `tailscale-operator` `v1.106.3` on `cl01tl`) and verify `hybrid-pq` handshakes via `tailscale status --verbose`.
- [x] Verify `X25519MLKEM768` on public endpoints and deploy default Traefik `TLSOption` (`minVersion: VersionTLS13`).
- [x] Audit where each workstation SSH key is used (hosts, GitHub, Gitea, Renovate, Gitea Actions, Vault/OpenBao), then add passphrases + macOS Keychain config (`AddKeysToAgent` / `UseKeychain`) to interactive SSH keys.
- [x] Upgrade Debian 12 hosts (`ps08rp`, `ps09rp`, `ps10rp`) to Debian 13 (Trixie) for `mlkem768x25519-sha256` KEX, and track OpenSSH 10.6+ availability across hosts (and DSM updates for `ps02sn`).
- [x] Migrate `id_rsa_host` and `id_rsa_vault` off RSA-3072 (and retire ECC ≤ 256-bit keys): moved active workstation keys to passphrase-protected `ecdsa-sha2-nistp521` (`id_ecdsa_521_*`), deleted `~/.ssh/old-keys/` after backing up `id_rsa_vault` in Vaultwarden and encrypting it on disk to `~/.ssh/id_rsa_vault.tar.gz.age`; rotated Renovate to `ecdsa-sha2-nistp521` and switched Komodo Periphery CI to ephemeral OpenBao SSH CA certs (ready to rotate to `mldsa44-ed25519` once OpenSSH 10.6+ lands).
- [x] Generate a hybrid PQ `age` key (`age-keygen -pq`) and audit VolSync/Backrest repository passphrase entropy.
- [x] Enable Cilium WireGuard transparent encryption (`nodeEncryption: false`) on `cl01tl` and verify with `cilium-dbg encrypt status`.
- [x] Provision internal `cert-manager` certs for OpenBao and transition OpenBao's TCP listener, Raft `retry_join`, ESO `ClusterSecretStore`, and unsealers from HTTP to TLS 1.3.

---

## Upstream Watchlist

The following items are tracked for future upgrades once upstream support lands:

- **OpenSSH 10.6+ (`mldsa44-ed25519`):** Rotate `ecdsa-sha2-nistp521` workstation/CI keys and the OpenBao SSH CA once macOS, Debian, GitHub, and Gitea support hybrid PQ SSH identity keys (and Synology DSM ships OpenSSH 9.9+/10.x for `ps02sn` PQ KEX).
- **Cilium WireGuard PQ:** Enable post-quantum WireGuard PSK rotation (e.g., Rosenpass) once supported upstream by Cilium.
- **Traefik Gateway API `TLSOption` ([`traefik/traefik#13818`](https://github.com/traefik/traefik/issues/13818)):** Once `kubernetesGateway` honors `TLSOption/default` (instead of auto-generating per-listener options), LAN Gateway API routes will also hard-reject TLS 1.2 (public traffic already enforces TLS 1.3 at Cloudflare edge, and LAN clients negotiate TLS 1.3 + `X25519MLKEM768` automatically).
- **X.509 ML-DSA Certificates (`cert-manager` / ACME / CNPG):** Migrate leaf and internal CA certificates from ECDSA/RSA to FIPS 204 ML-DSA once Let's Encrypt, `cert-manager`, and client trust stores adopt them.

---

## Future Hardening Addendum

Additional classical/in-transit and at-rest encryption gaps identified outside the initial PQC scope for future hardening:

### In-Transit

- **Rook-Ceph `msgr2` Wire Encryption & CephX `aes256k` (`hostNetwork`):** Ceph OSDs and monitors run with `hostNetwork: true`, bypassing Cilium WireGuard (`nodeEncryption: false`). `network.connections.encryption.enabled` was previously toggled off (`4ba3d47a`, Aug 2026) while keeping `compression.enabled: true` and `requireMsgr2: true`; re-enabling it requires testing `ms_mode=secure` with existing kernel RBD/CephFS mounts and `compression` disabled or verified. Additionally, upgrading `security.cephx.csi.keyType` from `aes` to `aes256k` is gated on Talos shipping **Linux kernel 7.0+**.
- **Upstream DNS (DoT / DoH):** Forward outbound DNS queries from LAN resolvers to upstream providers over DNS-over-TLS (DoT) or DNS-over-HTTPS (DoH) (e.g., Cloudflare `1.1.1.1` / Quad9 with TLS 1.3 + `X25519MLKEM768`) instead of plain UDP/53.
- **App-Layer TLS Defense-in-Depth (Optional):** Enable TLS on Valkey (`6379`) and `BackendTLSPolicy` for high-value `HTTPRoute` backends (e.g., Vaultwarden, Pocket ID, Gitea) to encrypt same-node pod-to-pod traffic in addition to Cilium WireGuard cross-node encryption.

### At-Rest (Physical Theft / Disk RMA)

- **Talos Node System Disks (`STATE` / `EPHEMERAL`):** Enable LUKS2 + TPM2 `systemDiskEncryption` in `talos-config/` when reprovisioning nodes to protect containerd layers and local kubelet state (Kubernetes `etcd` Secrets are already encrypted at rest via Talos `secretbox`).
- **Rook-Ceph OSD Disks:** Enable `encryptedDevice: true` when provisioning or rebuilding Ceph OSDs.
- **Host Volumes (`ps02sn` / `ps10rp`):** Optional volume/shared-folder encryption for non-Restic data on host storage (VolSync and Backrest backups are already end-to-end encrypted by Restic with AES-256-CTR and 256-bit passphrases before hitting disk).
