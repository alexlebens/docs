---
title: PiKVM Cert Renewal
description: Let's Encrypt cert renewal for PiKVM using DNS Challenge for Cloudflare
hero:
  layout: split-left
  tagline: Let's Encrypt cert renewal for PiKVM using DNS Challenge for Cloudflare
  image:
    file: '@assets/logos/pikvm.webp'
---

import { Aside } from '@astrojs/starlight/components';
import { Steps } from '@astrojs/starlight/components';

## Setup

For setup on the first time, and since I use [Cloudflare](https://www.cloudflare.com/), the '[certbot-dns-cloudflare](https://certbot-dns-cloudflare.readthedocs.io/en/stable/)' package should be installed using pacman. [Pacman](https://wiki.archlinux.org/title/Pacman) being the package manager for [Arch Linux](https://archlinux.org/) based distros, which is what [PiKVM](https://pikvm.org/) uses.

### Install Package

PiKVM also uses a read only file system by default for security reasons. Enable writes then install the package.
```bash
rw
```
```bash
pacman -S certbot-dns-cloudflare
```

### Create Configuration

<Aside type="tip">Link to the Cloudflare Dashboard [here](https://dash.cloudflare.com/).</Aside>

Next is to create the configuration file that certbot will use.

<Steps>
1. First make the directory for the configuration files.
    ```bash
    kvmd-pstrun -- mkdir -p /var/lib/kvmd/pst/data/certbot/runroot
    ```

2. Use the [nano](https://wiki.archlinux.org/title/Nano) file editor to create and edit the file. First open nano at the path.
    ```bash
    kvmd-pstrun -- nano /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```
3. Then add the Cloudflare API token with nano opened. Reference the [certbot docs here](https://certbot-dns-cloudflare.readthedocs.io/en/stable/#credentials). The API token from Cloudflare only needs `Zone:DNS:Edit` permissions. Store it in [OpenBao](https://docs.alexlebens.dev/applications/openbao/).
    ```
    # Cloudflare API token used by Certbot
    dns_cloudflare_api_token = <token secret>
    ```

4. Change the file permissions so only the owner of the file has access.
    ```bash
     kvmd-pstrun -- chmod 600 /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```

5. Change the owner to the `kvmd-certbot` user.
    ```bash
    kvmd-pstrun -- chown kvmd-certbot: /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```
</Steps>

### Generate Certificate

<Aside type="tip">The PiKVM device needs to have port 80 forwarded to it for the generation to work.</Aside>

Using the configuration for credentials, generate the certificate with the following. I use two DNS names, with `dv02kv` being the "device" name and the `pikvm` as a more human-readable alias.
```bash
kvmd-certbot certonly \
   --dns-cloudflare \
   --dns-cloudflare-propagation-seconds 60 \
   --dns-cloudflare-credentials /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth \
   --agree-tos \
   -n \
   --email <cloudflare user email> \
   -d pikvm.alexlebens.net \
   -d dv02kv.alexlebens.net
```

### Install Certificate

Run the following two commands to install the certificate into the web severs. This also restarts the servers to start using the certs right away.
```bash
kvmd-certbot install_nginx pikvm.alexlebens.net
```
```bash
kvmd-certbot install_vnc pikvm.alexlebens.net
```

With all edits complete, the file system can be set back to read only.
```bash 
ro   
```

## Renew Certificate

When the cert expires it has to be renewed, but this is a fairly simple command to run. Generally I leave the port forwarding off when I don't need it. So before running this command ensure the port forwarding to the device is enabled.
```bash
kvmd-certbot renew --force-renewal
```

### Automatic Renewal

If port forwarding is kept on a service can be activated that will renew when the cert gets close to expiration so no need to keep track or do it manually.

<Steps>
1. Enable read write mode to make changes.
    ```bash
    rw
    ```
  
1. Then enable the [Systemd](https://wiki.archlinux.org/title/Systemd) service
    ```bash
    systemctl enable --now kvmd-certbot.timer
    ```
  
2. Return to read-only mode.
    ```bash
    ro
    ```
</Steps>