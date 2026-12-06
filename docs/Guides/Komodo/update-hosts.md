---
title: Update Komodo Hosts
description: Steps followed to update the Periphery Agents on Komodo managed hosts
icon: lucide/server
---

[Komodo's Documentation](https://komo.do/docs/setup/connect-servers){ .md-button .md-button--primary }
&nbsp;&nbsp;&nbsp;[Application Docs](../../Applications/cl01tl/komodo){ .md-button }

=== "Automated (Gitea Actions)"

    Periphery agent updates are automated via the [`update-komodo-periphery`](https://gitea.alexlebens.dev/alexlebens/infrastructure/actions?workflow=update-komodo-periphery.yaml) workflow in the `infrastructure` repository.

    - **Automated Trigger**: Automatically runs on merge to `main` and uses [`.mise/tasks/gitea/detect-periphery`](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/.mise/tasks/gitea/detect-periphery) to scope updates only to the affected hosts:
        - `hosts/*/komodo-periphery/**` → dynamically triggers only the modified Docker Compose host(s) (including Tailscale sidecar updates)
        - `clusters/cl01tl/helm/komodo/**` → triggers systemd-managed hosts (`ps08rp` and `ps09rp`)
    - **Manual Dispatch**: Can be triggered manually via `workflow_dispatch` on the Actions page with a selectable `target_host` (`all`, `pd05wd`, `ps02sn`, `ps10rp`, `ps08rp`, or `ps09rp`).
    - **Host Jobs**:
        - **SSH Authentication**: Each host job generates an ephemeral `ecdsa-sha2-nistp521` keypair at runtime and signs it via OpenBao's SSH CA (`ssh-client-signer`) using [`.mise/tasks/gitea/ssh-cert`](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/.mise/tasks/gitea/ssh-cert) (authenticating via the runner's Kubernetes ServiceAccount JWT), eliminating static long-lived SSH keys in Gitea Actions.
        - **Docker Compose (`pd05wd`, `ps02sn`, `ps10rp`)**: Executed via [`.mise/tasks/host/deploy-compose`](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/.mise/tasks/host/deploy-compose). SSHs into the host (port `22222` for WSL on `pd05wd`), waits for any in-flight `docker compose` stack deployments to finish, pulls git updates, and runs `docker compose down` and `docker compose up -d` with status checks. (See the [Synology Docker & GitOps Setup Guide](../../Infrastructure/Configuration/synology-docker.md) for DSM host configuration on `ps02sn` and the [Headless WSL 2 Docker Guide](../../Infrastructure/Configuration/pd05wd-headless-docker.md) for `pd05wd`).
        - **Systemd (`ps08rp`, `ps09rp`)**: Executed via [`.mise/tasks/host/update-periphery`](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/.mise/tasks/host/update-periphery). SSHs into the host, waits for any in-flight `docker compose` stack deployments to finish, configures a `KillMode=process` systemd drop-in override, and runs the official idempotent `setup-periphery.py` script with health verification.
    - **Notifications**: Sends an [ntfy](https://ntfy.alexlebens.dev) status alert at the conclusion of each host's job (success or failure).

=== "Systemd Managed Hosts"

    !!! note

        These hosts are on the same network as Komodo and have direct access. For simplicity, they run as a [systemd](https://systemd.io/) service.

    1. SSH to the host.
        ````bash
        ssh <hostname>
        ````

    2. Switch user to root.
        ````bash
        sudo su
        ````

    3. Run the followoing command. It is repeatable and non-destructive and will update to the latest version.
        ````bash
        curl -sSL https://raw.githubusercontent.com/moghtech/komodo/main/scripts/setup-periphery.py \
          | python3 - --core-address="https://komodo.alexlebens.dev"
        ````

    4. Verify updates on the [Komodo servers page.](https://komodo.alexlebens.dev/servers)

=== "Docker Managed Hosts"

    !!! note

        These hosts are not on the network and need some kind of VPN connection, such as [Tailscale](https://tailscale.com/). Because of this requirement it becomes simpler to use containers and [Docker networks](https://docs.docker.com/engine/network/).

      The hosts should have their [compose](https://docs.docker.com/compose/) files defined in the [infrastructure repository](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/hosts). Therefore, [Renovate](https://gitea.alexlebens.dev/alexlebens/infrastructure/actions?workflow=renovate.yaml&actor=0&status=0) will make updates to those files.

    1. SSH to the host and switch user to root.
        ````bash
        ssh <hostname>
        ````

    2. Change directory to where the local git folder is. This can vary per host, but the default should be in the /opt/compose folder.
        ````bash
        cd /opt/compose/infrastructure
        ````

    3. Pull the latest changes.
        ````bash
        git pull
        ````

    4. Change directory to the host and Komodo app.
        ````bash
        cd /opt/compose/infrastructure/hosts/<host>/komodo-periphery
        ````

    5. Bring down the current stack.
        ````bash
        docker compose down
        ````

    6. Bring down the stack back up. This should pull the latest image.
        ````bash
        docker compose up -d
        ````

    7. Verify updates on the Komodo servers page.

        [Komodo](https://komodo.alexlebens.dev/servers)
