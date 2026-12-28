---
title: OpenBao CLI Multi-Cluster Authentication
description: Non-browser macOS CLI authentication (bao-login), per-cluster Keychain token helper, and multi-cluster SSH signing (boar) across cl01tl and cl02tl
icon: simple/openbao
---

<h1 align="center">OpenBao CLI Multi-Cluster Authentication</h1>

<div align="center">
  <a href="../../Applications/cl01tl/openbao.md" class="md-button">OpenBao (cl01tl)</a>&nbsp;&nbsp;
  <a href="../../Applications/cl02tl/openbao.md" class="md-button">OpenBao (cl02tl)</a>&nbsp;&nbsp;
  <a href="./bao-ssh-ca.md" class="md-button">SSH CA Guide</a>
</div>

</br>

This guide documents a non-browser macOS CLI authentication workflow for both OpenBao clusters (`cl01tl` and `cl02tl`). It combines AppRole credentials stored in macOS Keychain, a `BAO_ADDR`-scoped `token_helper`, a `bao-login` zsh function for switching clusters with per-tab isolation, and a `boar` script for SSH certificate signing with automatic failover.

---

## 1. Endpoints & Keychain Naming

### OpenBao Endpoints

| Cluster Alias | Endpoint URL                                    | Notes                                        |
| :------------ | :---------------------------------------------- | :------------------------------------------- |
| `cl01tl`      | `https://bao.alexlebens.dev`                    | Primary LAN endpoint (`traefik-gateway`)     |
| `cl01tl-ts`   | `https://openbao-cl01tl.boreal-beaufort.ts.net` | Tailscale endpoint (reuses `cl01tl` creds)   |
| `cl02tl`      | `https://cl02tl.bao.alexlebens.dev`             | Standalone out-of-band / auto-unseal cluster |

### macOS Keychain Service Names

| Keychain Service Name                 | Managed By         | Purpose                                              |
| :------------------------------------ | :----------------- | :--------------------------------------------------- |
| `bao-token:<BAO_ADDR>`                | `bao-token-helper` | Cached OpenBao token, scoped per endpoint URL        |
| `bao-approle-<cluster>-role-id`       | Manual setup       | Admin CLI AppRole `role_id` used by `bao-login`      |
| `bao-approle-<cluster>-secret-id`     | Manual setup       | Admin CLI AppRole `secret_id` used by `bao-login`    |
| `bao-approle-<cluster>-ssh-role-id`   | Manual setup       | Scoped SSH-signer AppRole `role_id` used by `boar`   |
| `bao-approle-<cluster>-ssh-secret-id` | Manual setup       | Scoped SSH-signer AppRole `secret_id` used by `boar` |

---

## 2. Per-Cluster Keychain `token_helper`

By default, `bao` stores a single plaintext token in `~/.bao-token`. Switching between `cl01tl` and `cl02tl` overwrites the active session. OpenBao passes `BAO_ADDR` into a configured `token_helper`, allowing tokens to be stored separately per endpoint in macOS Keychain.

### Step 1: Create `~/.local/bin/bao-token-helper`

```zsh
#!/bin/zsh
set -euo pipefail

service="bao-token:${BAO_ADDR:-default}"

case "${1:-}" in
  get)
    security find-generic-password -a "$USER" -s "$service" -w 2>/dev/null || true
    ;;
  store)
    token="$(cat)"
    security add-generic-password -U -a "$USER" -s "$service" -w "$token" >/dev/null
    ;;
  erase)
    security delete-generic-password -a "$USER" -s "$service" >/dev/null 2>&1 || true
    ;;
  *)
    exit 1
    ;;
esac
```

Make it executable:

```zsh
chmod +x ~/.local/bin/bao-token-helper
```

### Step 2: Configure `~/.bao`

Point the OpenBao CLI at the helper (replace `<username>` with your macOS username):

```hcl
token_helper = "/Users/<username>/.local/bin/bao-token-helper"
```

---

## 3. OpenBao AppRole Setup (per Cluster)

Run these commands once on each cluster (`cl01tl` and `cl02tl`) while authenticated as an admin.

### Step 1: Enable AppRole & Create `cli-admin` Role (for `bao-login`)

```zsh
# Run once per cluster:
#   CLUSTER="cl01tl" BAO_ADDR="https://bao.alexlebens.dev"
#   CLUSTER="cl02tl" BAO_ADDR="https://cl02tl.bao.alexlebens.dev"
CLUSTER="cl01tl"
export BAO_ADDR="https://bao.alexlebens.dev"

# Enable approle if not already enabled on this cluster
bao auth enable approle 2>/dev/null || true

# Bind to your admin policy (adjust policy name if yours differs, e.g. platform-admin)
bao write auth/approle/role/cli-admin \
  token_policies="admin" \
  token_ttl="4h" \
  token_max_ttl="12h" \
  secret_id_ttl="0"

role_id="$(bao read -field=role_id auth/approle/role/cli-admin/role-id)"
secret_id="$(bao write -f -field=secret_id auth/approle/role/cli-admin/secret-id)"

security add-generic-password -U -a "$USER" -s "bao-approle-${CLUSTER}-role-id" -w "$role_id"
security add-generic-password -U -a "$USER" -s "bao-approle-${CLUSTER}-secret-id" -w "$secret_id"
```

> [!NOTE]
> For tighter security, set a finite `secret_id_ttl` (for example `90d`) and rotate the stored `secret_id` periodically, or configure the macOS Keychain item to require authentication on read.

### Step 2: Create Scoped `ssh-signer` Policy & AppRole (for `boar`)

Create a least-privilege policy and AppRole on both `cl01tl` and `cl02tl` so `boar` can only sign SSH certificates:

```zsh
# Run once per cluster:
#   CLUSTER="cl01tl" BAO_ADDR="https://bao.alexlebens.dev"
#   CLUSTER="cl02tl" BAO_ADDR="https://cl02tl.bao.alexlebens.dev"
CLUSTER="cl01tl"
export BAO_ADDR="https://bao.alexlebens.dev"

bao policy write ssh-signer - <<'EOF'
path "ssh-client-signer/sign/alexlebens" {
  capabilities = ["update"]
}
EOF

bao write auth/approle/role/ssh-signer \
  token_policies="ssh-signer" \
  token_ttl="15m" \
  token_max_ttl="30m" \
  secret_id_ttl="0"

ssh_role_id="$(bao read -field=role_id auth/approle/role/ssh-signer/role-id)"
ssh_secret_id="$(bao write -f -field=secret_id auth/approle/role/ssh-signer/secret-id)"

security add-generic-password -U -a "$USER" -s "bao-approle-${CLUSTER}-ssh-role-id" -w "$ssh_role_id"
security add-generic-password -U -a "$USER" -s "bao-approle-${CLUSTER}-ssh-secret-id" -w "$ssh_secret_id"
```

> [!TIP]
> You can either import the **same SSH CA keypair** into both `cl01tl` and `cl02tl` (no target host changes required) or generate a **separate CA keypair** on `cl02tl` for independent revocation. OpenSSH supports multiple CA public keys in `/etc/ssh/trusted-user-ca-keys.pem`, one per line:
>
> ```bash
> curl -fsSL https://cl02tl.bao.alexlebens.dev/v1/ssh-client-signer/public_key >> /etc/ssh/trusted-user-ca-keys.pem
> ```

If you already stored legacy unscoped `bao-approle-ssh-{role,secret}-id` items for `cl01tl`, copy them into the new `cl01tl`-scoped names:

```zsh
security add-generic-password -U -a "$USER" -s "bao-approle-cl01tl-ssh-role-id" \
  -w "$(security find-generic-password -a "$USER" -s "bao-approle-ssh-role-id" -w)"
security add-generic-password -U -a "$USER" -s "bao-approle-cl01tl-ssh-secret-id" \
  -w "$(security find-generic-password -a "$USER" -s "bao-approle-ssh-secret-id" -w)"
```

---

## 4. Multi-Cluster CLI Login (`bao-login`)

Add the `bao-login` function directly to `~/.zshrc`. Because it runs in the current shell rather than a subshell, each terminal tab maintains its own independent `BAO_CLUSTER` and `BAO_ADDR`.

```zsh
typeset -gA BAO_CLUSTERS=(
  cl01tl    "https://bao.alexlebens.dev"
  cl01tl-ts "https://openbao-cl01tl.boreal-beaufort.ts.net"
  cl02tl    "https://cl02tl.bao.alexlebens.dev"
)

bao-login() {
  local cluster="${1:-}"

  if [[ -z "$cluster" ]]; then
    if command -v fzf >/dev/null 2>&1; then
      cluster="$(printf '%s\n' "${(@k)BAO_CLUSTERS}" | sort | fzf --prompt='OpenBao cluster> ')" || return 1
    else
      echo "Usage: bao-login <${(j:|:)${(@ko)BAO_CLUSTERS}}>"
      echo "Current: ${BAO_CLUSTER:-none} (${BAO_ADDR:-unset})"
      return 1
    fi
  fi

  local addr="${BAO_CLUSTERS[$cluster]:-}"
  if [[ -z "$addr" ]]; then
    echo "Unknown cluster '$cluster'. Available: ${(ko)BAO_CLUSTERS}" >&2
    return 1
  fi

  export BAO_CLUSTER="$cluster"
  export BAO_ADDR="$addr"
  unset BAO_TOKEN # let token_helper manage per-BAO_ADDR tokens

  # Map tailscale alias back to cl01tl keychain credentials
  local cred_cluster="${cluster%-ts}"

  if ! bao token lookup >/dev/null 2>&1; then
    local role_id secret_id token
    role_id="$(security find-generic-password -a "$USER" -s "bao-approle-${cred_cluster}-role-id" -w 2>/dev/null)"
    secret_id="$(security find-generic-password -a "$USER" -s "bao-approle-${cred_cluster}-secret-id" -w 2>/dev/null)"
    if [[ -z "$role_id" || -z "$secret_id" ]]; then
      echo "Missing Keychain AppRole creds for '${cred_cluster}' (bao-approle-${cred_cluster}-{role,secret}-id)" >&2
      return 1
    fi
    token="$(bao write -field=token auth/approle/login role_id="$role_id" secret_id="$secret_id")" || return 1
    printf '%s' "$token" | bao login -no-print - >/dev/null || return 1
  fi

  printf "  \033[32m✓\033[0m OpenBao: %s (%s)\n" "$BAO_CLUSTER" "$BAO_ADDR"
}
```

Usage:

```zsh
bao-login cl01tl     # Switch to cl01tl, reuse cached Keychain token or log in via AppRole
bao-login cl02tl     # Switch to cl02tl without disturbing the cl01tl token
bao-login cl01tl-ts  # Switch to cl01tl via Tailscale endpoint
bao-login            # Interactive fzf picker (or show usage & current cluster)
```

---

## 5. Multi-Cluster SSH Certificate Renewal (`boar`)

Create `~/.local/bin/boar` (`chmod +x ~/.local/bin/boar`). It:

- Tries `cl01tl` first and automatically falls back to `cl02tl` if `cl01tl` is unreachable, sealed, or missing Keychain credentials (`BAO_CLIENT_TIMEOUT="5s"`).
- Accepts an optional cluster argument (`boar cl01tl` or `boar cl02tl`) to force a specific signer.
- Passes `BAO_ADDR` and `BAO_TOKEN` inline so it never overwrites your interactive `bao-login` session or Keychain token cache.
- Writes `~/.ssh/id_ecdsa_521_host-cert.pub` only after signing succeeds, preventing outages from truncating an existing valid certificate.

```zsh
#!/bin/zsh
set -euo pipefail

typeset -A BAO_SSH_ADDRS=(
  cl01tl "https://bao.alexlebens.dev"
  cl02tl "https://cl02tl.bao.alexlebens.dev"
)

# Default order: cl01tl first, fall back to cl02tl
if [[ -n "${1:-}" ]]; then
  if [[ -z "${BAO_SSH_ADDRS[$1]:-}" ]]; then
    echo "Usage: boar [cl01tl|cl02tl]" >&2
    exit 1
  fi
  targets=("$1")
else
  targets=(cl01tl cl02tl)
fi

sign_with_cluster() {
  local cluster="$1"
  local addr="${BAO_SSH_ADDRS[$cluster]}"
  local role_id secret_id token cert

  role_id="$(security find-generic-password -a "$USER" -s "bao-approle-${cluster}-ssh-role-id" -w 2>/dev/null || true)"
  secret_id="$(security find-generic-password -a "$USER" -s "bao-approle-${cluster}-ssh-secret-id" -w 2>/dev/null || true)"
  if [[ -z "$role_id" || -z "$secret_id" ]]; then
    echo "  >> Skipping ${cluster}: missing Keychain creds (bao-approle-${cluster}-ssh-{role,secret}-id)" >&2
    return 1
  fi

  token="$(BAO_ADDR="$addr" BAO_CLIENT_TIMEOUT="5s" \
    bao write -field=token auth/approle/login role_id="$role_id" secret_id="$secret_id" 2>/dev/null)" || return 1

  cert="$(BAO_ADDR="$addr" BAO_TOKEN="$token" BAO_CLIENT_TIMEOUT="5s" \
    bao write -field=signed_key ssh-client-signer/sign/alexlebens \
      public_key=@"$HOME/.ssh/id_ecdsa_521_host.pub" 2>/dev/null)" || return 1

  printf '%s\n' "$cert" > "$HOME/.ssh/id_ecdsa_521_host-cert.pub"
  printf "  \033[32m✓\033[0m SSH certificate renewed via %s (%s): ~/.ssh/id_ecdsa_521_host-cert.pub\n" "$cluster" "$addr"
}

echo ""
for cluster in "${targets[@]}"; do
  echo "  >> Signing SSH key via ${cluster} ..."
  if sign_with_cluster "$cluster"; then
    exit 0
  fi
  echo "  >> ${cluster} failed, trying next ..." >&2
done

printf "  \033[31m✗\033[0m Failed to sign SSH key on all OpenBao instances\n" >&2
exit 1
```

---

## 6. Verification & Troubleshooting

Verify both `bao-login` sessions stay isolated and valid:

```zsh
bao-login cl01tl && bao token lookup
bao-login cl02tl && bao token lookup
```

Verify `boar` failover and explicit cluster signing, then inspect the resulting certificate:

```zsh
boar && ssh-keygen -Lf ~/.ssh/id_ecdsa_521_host-cert.pub
boar cl01tl && ssh-keygen -Lf ~/.ssh/id_ecdsa_521_host-cert.pub
boar cl02tl && ssh-keygen -Lf ~/.ssh/id_ecdsa_521_host-cert.pub
```

If `bao-login` or `boar` reports missing Keychain entries, verify the service names stored for your user:

```zsh
security find-generic-password -a "$USER" -s "bao-approle-cl01tl-role-id" >/dev/null && echo "cl01tl cli ok"
security find-generic-password -a "$USER" -s "bao-approle-cl02tl-role-id" >/dev/null && echo "cl02tl cli ok"
security find-generic-password -a "$USER" -s "bao-approle-cl01tl-ssh-role-id" >/dev/null && echo "cl01tl ssh ok"
security find-generic-password -a "$USER" -s "bao-approle-cl02tl-ssh-role-id" >/dev/null && echo "cl02tl ssh ok"
```
