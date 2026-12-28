---
title: Headless WSL 2 Docker (pd05wd)
description: Headless Docker CE engine setup in WSL 2 with NVIDIA GPU passthrough and Komodo Periphery on pd05wd
icon: simple/docker
---

<h1 align="center">Headless WSL 2 Docker on pd05wd</h1>

<figure markdown="span">
  ![Docker](/images/logos/komodo.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Headless Docker CE running in WSL 2 with NVIDIA GPU passthrough on pd05wd.</figcaption>
</figure>

</br>

## Overview

`pd05wd` is a dedicated Windows workstation equipped with an NVIDIA GPU for accelerated AI workloads ([Stable Diffusion WebUI Forge](../../Applications/pd05wd/forge.md) and [llama-server](../../Applications/pd05wd/llama-server.md)).

While Docker Desktop is standard on Windows, it requires an active GUI session, user login, and system tray execution. By replacing Docker Desktop with **native Docker Engine (`docker-ce`) inside WSL 2**, `pd05wd` operates as a **100% headless server**:

- **No Docker Desktop GUI:** Zero desktop memory footprint or background tray processes.
- **Headless Boot:** Docker and WSL 2 start on system boot via Windows Task Scheduler without requiring a Windows user to log in.
- **Full NVIDIA GPU Passthrough:** Native CUDA support via the standard Windows NVIDIA driver and NVIDIA Container Toolkit.
- **Direct LAN & Komodo Management:** Managed remotely via [Komodo Periphery](../../Applications/pd05wd/komodo-periphery.md) over direct UniFi inter-VLAN routing (`10.230.0.130:8120`).

---

## Migration & Setup Guide

### 1. Remove Docker Desktop

1. Open Windows **Settings** &rarr; **Apps** &rarr; **Installed apps**.
2. Locate **Docker Desktop** and click **Uninstall**.
3. Reboot `pd05wd` when prompted.

---

### 2. Configure Ubuntu in WSL 2 with `systemd`

1. Open Windows PowerShell as Administrator and verify WSL is up to date:
    ```powershell
    wsl --update
    wsl --install -d Ubuntu
    ```
2. Launch into the Ubuntu distribution:
    ```powershell
    wsl -d Ubuntu
    ```
3. Enable `systemd` in `/etc/wsl.conf` to allow services to start automatically:
    ```bash
    sudo tee /etc/wsl.conf <<'EOF'
    [boot]
    systemd=true

    [network]
    generateResolvConf=true
    EOF
    ```
4. Configure **Mirrored Mode networking** on the Windows host (`C:\Users\<username>\.wslconfig`) and allow the required inbound ports through the Hyper-V Firewall so containers running with `network_mode: host` bind directly to `10.230.0.130`:
    ```ini
    [wsl2]
    networkingMode=mirrored
    hostAddressLoopback=true
    ```
    In an Administrator PowerShell prompt, allow inbound ports through the Hyper-V and Windows firewalls and ensure the Windows Tailscale client does not hijack local subnet routes (`--accept-routes=false`):
    ```powershell
    tailscale set --accept-routes=false

    New-NetFirewallHyperVRule -Name "WSL-Homelab" `
      -DisplayName "Allow WSL AI & Komodo Ports" `
      -Direction Inbound `
      -VMCreatorId '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' `
      -Protocol TCP `
      -LocalPorts 7860,8080,8081,8120,22222 `
      -Profile Any `
      -Action Allow

    netsh --% advfirewall firewall add rule name="WSL_Ports" dir=in action=allow protocol=TCP localport=7860,8080,8081,8120,22222 profile=any
    ```
5. Restart WSL from PowerShell to initialize systemd and mirrored networking:
    ```powershell
    wsl --shutdown
    wsl -d Ubuntu
    ```

---

### 3. Install Native Docker CE Engine

Inside your Ubuntu WSL terminal:

1. **Add Docker's official GPG key and repository:**

    ```bash
    sudo apt update
    sudo apt install -y ca-certificates curl gnupg lsb-release

    sudo install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    sudo chmod a+r /etc/apt/keyrings/docker.gpg

    echo \
      "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
      $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
    ```

2. **Install Docker packages and Compose plugin:**

    ```bash
    sudo apt update
    sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

3. **Grant non-root access and enable service:**
    ```bash
    sudo usermod -aG docker $USER
    sudo systemctl enable --now docker
    ```

---

### 4. Configure NVIDIA Container Toolkit (GPU Passthrough)

WSL 2 interfaces directly with the Windows host NVIDIA display driver, but Docker requires the container runtime hook:

1. **Install the NVIDIA Container Toolkit:**

    ```bash
    curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg
    curl -s -L https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list | \
      sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' | \
      sudo tee /etc/apt/sources.list.d/nvidia-container-toolkit.list

    sudo apt update && sudo apt install -y nvidia-container-toolkit
    ```

2. **Configure Docker daemon for NVIDIA runtime:**

    ```bash
    sudo nvidia-ctk runtime configure --runtime=docker
    sudo systemctl restart docker
    ```

3. **Validate GPU Passthrough:**
    ```bash
    docker run --rm --gpus all nvidia/cuda:12.6.0-base-ubuntu22.04 nvidia-smi
    ```
    The host GPU model, driver version, and available VRAM should be displayed.

---

### 5. Automated Headless Startup on Boot

By default, WSL 2 only initializes when an interactive terminal or user session starts. To run Docker headless on system power-on without logging into Windows:

1. Press `Win + R`, enter `taskschd.msc`, and open **Task Scheduler**.
2. Select **Create Task...** in the right sidebar:
    - **General:**
        - Name: `Start WSL2 Headless Docker`
        - User Account: `SYSTEM` (or Administrator)
        - Select: **Run whether user is logged on or not**
        - Check: **Run with highest privileges**
    - **Triggers:**
        - New &rarr; Begin the task: **At startup**
    - **Actions:**
        - New &rarr; Action: **Start a program**
        - Program/script: `wsl.exe`
        - Arguments: `-d Ubuntu -u root -- systemctl start docker`
    - **Settings:**
        - Uncheck: _Stop the task if it runs longer than_
3. Save the task and enter your Windows credentials.

---

### 6. Deploy Komodo Periphery

With Docker running headlessly, initialize the Komodo agent so all stacks can be managed from Komodo Core:

1. Clone the repository inside Ubuntu:
    ```bash
    mkdir -p /home/alexlebens/projects
    git clone https://gitea.alexlebens.dev/alexlebens/infrastructure.git /home/alexlebens/projects/infrastructure
    cd /home/alexlebens/projects/infrastructure/hosts/pd05wd/komodo-periphery
    ```
2. Populate the passkey in `.komodo-env`:
    ```bash
    echo "PERIPHERY_PASSKEY=<your-secret-passkey>" > .komodo-env
    ```
3. Start the periphery stack:
    ```bash
    docker compose up -d
    ```

In Komodo Core (`https://komodo.alexlebens.dev`), register `pd05wd` using its direct inter-VLAN IP:

- **Server Address:** `http://10.230.0.130:8120` (or `http://pd05wd.alexlebens.dev:8120`)
- **Fallback Address:** `http://komodo-periphery-pd05wd:8120`

All local AI stacks (`llama-server`, `forge`) can now be deployed, restarted, and monitored remotely via Komodo with zero Docker Desktop GUI requirement.
