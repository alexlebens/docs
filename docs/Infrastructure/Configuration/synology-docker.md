---
title: Synology Docker & GitOps Setup (ps02sn)
description: Hardening Synology DSM for headless GitOps, non-root Docker execution, modern Compose, and automated Komodo deployment
icon: simple/synology
---

<h1 align="center">Synology Docker &amp; GitOps Setup on ps02sn</h1>

<figure markdown="span">
  ![Synology RS2418RP+](/images/devices/synology-RS2418RP.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Configuring Synology DSM on ps02sn for non-root Docker Compose management and automated GitOps deployments.</figcaption>
</figure>

</br>

## Overview

`ps02sn` is a rack-mounted [Synology RS2418RP+](../../Hardware/synology-nas.md) NAS that provides primary bulk storage ([Garage S3](../../Applications/ps02sn/garage.md), NFS mounts) and containerized edge services managed via [Komodo Periphery](../../Applications/ps02sn/komodo-periphery.md).

While Synology provides the **Container Manager** package for running Docker containers via DSM's web UI, automating deployments via CI/CD (such as Gitea Actions in the [`update-komodo-periphery`](../../Guides/Komodo/update-hosts.md) workflow) requires configuring Synology DSM to support:

1. **Non-root SSH public key authentication**
2. **Git installation and non-interactive PATH availability**
3. **Non-root Docker daemon access with DSM reboot persistence**
4. **Upgraded Docker Compose CLI plugin** (replacing DSM's outdated stock binary)
5. **Decoupled repository and persistent data storage paths**
6. **Suppression of container restart notification emails**

---

## Configuration & Runbook

### 1. User Home Service & SSH Key Authentication

Synology DSM disables user home directories by default, causing broken symlinks at `/var/services/homes/<username>` and failing `ssh-copy-id`. Additionally, Synology's OpenSSH server strictly enforces directory permissions.

#### Enable User Home Service

1. Open the DSM web interface &rarr; **Control Panel** &rarr; **User & Group**.
2. Navigate to the **Advanced** tab.
3. Scroll down to **User Home** and check **Enable user home service**.
4. Select your primary storage volume (`volume1`) and click **Apply**.

#### Set Strict Permissions

Run the following on `ps02sn` (or via root terminal) to ensure SSH key authentication works reliably:

```bash
# Ensure parent volume is traversable by sshd (755)
sudo chmod 755 /volume1/homes

# Ensure user directory and .ssh are strictly protected (700)
sudo mkdir -p /volume1/homes/alexlebens/.ssh
sudo chown -R alexlebens:users /volume1/homes/alexlebens
sudo chmod 700 /volume1/homes/alexlebens
sudo chmod 700 /volume1/homes/alexlebens/.ssh

# Authorize your deployment key and lock permissions (600)
sudo chmod 600 /volume1/homes/alexlebens/.ssh/authorized_keys
```

---

### 2. Install Git

Synology base DSM does not include `git` in the default system binaries.

1. Open DSM **Package Center**.
2. Search for **Git Server** (official Synology package) and click **Install**.
3. Symlink the binary to `/usr/local/bin` to ensure availability across user sessions:
    ```bash
    sudo ln -sf /var/packages/Git/target/bin/git /usr/local/bin/git
    ```

#### Non-Interactive SSH PATH

Non-interactive SSH executions (`ssh user@host bash -s`) do not source `/etc/profile`, resulting in a stripped `PATH` (`/usr/bin:/bin:/usr/sbin:/sbin`). Remote deployment scripts must explicitly export:

```bash
export PATH="/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:/sbin:${PATH:-}"
```

---

### 3. Non-Root Docker Daemon Permissions

By default, `/var/run/docker.sock` is owned by `root:root` with mode `660`. Non-root users (`alexlebens`) cannot query the Docker socket without elevation.

#### Add User to Docker Group

```bash
# Create the docker group with alexlebens as a member
sudo synogroup --add docker alexlebens 2>/dev/null || sudo synogroup --member docker alexlebens

# Grant socket ownership to the docker group
sudo chown root:docker /var/run/docker.sock
sudo chmod 660 /var/run/docker.sock
```

#### Persist Permissions Across DSM Reboots

> [!IMPORTANT]
> When Synology DSM reboots or Container Manager updates, DSM recreates `/var/run/docker.sock` with `root:root` ownership, revoking non-root access.

To ensure permissions persist across system reboots:

1. Open DSM &rarr; **Control Panel** &rarr; **Task Scheduler**.
2. Click **Create** &rarr; **Triggered Task** &rarr; **User-defined script**.
3. Configure the task:
    - **General Settings**:
        - **Task**: `Fix Docker Socket Permissions`
        - **User**: `root`
        - **Event**: `Boot-up`
    - **Task Settings**:
        - **User-defined script**:
            ```bash
            chown root:docker /var/run/docker.sock && chmod 660 /var/run/docker.sock
            ```
4. Click **OK** to save.

---

### 4. Upgrade Docker Compose CLI Plugin

Synology Container Manager ships with an outdated version of Docker Compose (`v2.20.1`). This version rejects modern Compose specification attributes, such as:

```yaml
env_file:
    - path: .env
      required: false # Fails with: env_file.0 must be a string in Compose <= v2.23
```

Because modern repositories use `required: false` to allow local `.env` secrets to remain gitignored during static linting (`docker compose config`), Docker Compose must be upgraded to **v2.24+**.

#### Install Modern Compose Binary (v2.29+)

On `ps02sn`, install the official x86_64 binary into `/usr/local/bin` and the user's Docker CLI plugin directory:

```bash
# Download official Docker Compose release
sudo curl -sSL -o /usr/local/bin/docker-compose https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64
sudo chmod +x /usr/local/bin/docker-compose

# Symlink into CLI plugins for Docker CLI integration (docker compose ...)
mkdir -p /volume1/homes/alexlebens/.docker/cli-plugins
ln -sf /usr/local/bin/docker-compose /volume1/homes/alexlebens/.docker/cli-plugins/docker-compose

# Verify version
docker compose version
# Output: Docker Compose version v2.29.7
```

---

### 5. Repository & Directory Structure

To maintain clean GitOps separation, application definitions are separated from runtime application data:

| Directory                          | Purpose                                                | Managed By                 |
| ---------------------------------- | ------------------------------------------------------ | -------------------------- |
| `/volume1/docker/infrastructure`   | Cloned git repository containing Compose definitions   | Gitea Actions (`git pull`) |
| `/volume1/docker/komodo-periphery` | Persistent application data volume (`keys/`, `repos/`) | Komodo Periphery container |

#### Cloning the Repository

```bash
cd /volume1/docker
git clone https://gitea.alexlebens.dev/alexlebens/infrastructure.git
chown -R alexlebens:users /volume1/docker/infrastructure
```

#### Secrets Management

Local environment files (e.g. `.env`) contain sensitive host tokens and are gitignored:

```bash
# Copy local secrets into the active repo location
cp /volume1/docker/komodo-periphery/.env /volume1/docker/infrastructure/hosts/ps02sn/komodo-periphery/.env
chown alexlebens:users /volume1/docker/infrastructure/hosts/ps02sn/komodo-periphery/.env
```

---

### 6. Silence Container Restart Email Notifications

By default, Synology DSM sends an email alert whenever a container stops or restarts, creating spam during automated deployments (`docker compose down && docker compose up`).

1. Open DSM **Control Panel** &rarr; **Notification**.
2. Select the **Rules** tab.
3. In the search box, filter by **`Container`**.
4. Locate the **Container Manager** (or **Docker**) events:
    - _Container stopped unexpectedly_
    - _Container stopped_
    - _Container restarted_
5. **Uncheck** the **Email** column for these events.
6. Click **Apply**.

---

## Related Documentation

- [ps02sn Hardware Overview](../../Hardware/synology-nas.md)
- [Komodo Periphery Application Docs](../../Applications/ps02sn/komodo-periphery.md)
- [Automated Periphery Host Update Guide](../../Guides/Komodo/update-hosts.md)
- [Synology Centralized Syslog Configuration](synology-logging.md)
- [Synology NFS Block Size Tuning](synology-nfs-tuning.md)
