---
title: Update Komodo Hosts
description: Steps followed to update the Periphery Agents on Komodo managed hosts
icon: lucide/server
---

[Komodo's Documentation](https://komo.do/docs/setup/connect-servers){ .md-button .md-button--primary }
&nbsp;&nbsp;&nbsp;[Application Docs](../../Applications/cl01tl/komodo){ .md-button }

=== "Automated (GitLab CI)"

    Periphery agent updates are automated via the [`update-komodo-periphery`](https://gitlab.alexlebens.dev/homelab/infrastructure/-/blob/main/.gitlab-ci.yml) job in the `infrastructure` project's GitLab CI pipeline (`homelab/infrastructure`).

    - **Automated Trigger**: Runs on a push to `main` that changes `hosts/*/komodo-periphery/**`, `clusters/cl01tl/helm/komodo/**`, `.mise/tasks/host/**`, `.mise/lib/remote-*.sh`, `.mise/tasks/ci/detect-periphery`, or `.gitlab-ci.yml`. The `detect-periphery` job (`mise run ci:detect-periphery`) scopes the update to the affected Docker Compose host(s) (`COMPOSE_HOSTS`).
    - **Manual Run**: Start a `web` pipeline on `main` (**Build → Pipelines → New pipeline**) with the variable `RUN_UPDATE_PERIPHERY=true`; this targets all Compose hosts (`ps10rp`, `ps02sn`, `pd05wd`).
    - **Host Deployment**:
        - **SSH Authentication**: The job requests a GitLab ID token (`OPENBAO_ID_TOKEN`) and runs `mise run ci:ssh-cert` (`.mise/tasks/ci/ssh-cert`), which authenticates to OpenBao (JWT auth, or Kubernetes ServiceAccount auth as a fallback) and signs an ephemeral keypair via OpenBao's SSH CA, eliminating static long-lived SSH keys in CI.
        - **Docker Compose (`pd05wd`, `ps02sn`, `ps10rp`)**: Executed via [`.mise/tasks/host/deploy-compose`](https://gitlab.alexlebens.dev/homelab/infrastructure/-/blob/main/.mise/tasks/host/deploy-compose). SSHs into the host (port `22222` for WSL on `pd05wd`), waits for any in-flight `docker compose` stack deployments to finish, pulls git updates, and runs `docker compose down` and `docker compose up -d` with status checks. (See the [Synology Docker & GitOps Setup Guide](../../Infrastructure/Configuration/synology-docker.md) for DSM host configuration on `ps02sn` and the [Headless WSL 2 Docker Guide](../../Infrastructure/Configuration/pd05wd-headless-docker.md) for `pd05wd`).
    - **Systemd hosts (`ps08rp`, `ps09rp`)**: The CI job only loops over the Compose hosts; update these manually using the "Systemd Managed Hosts" tab.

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
