---
title: PiKVM Cert Renewal
description: Let's Encrypt cert renewal for PiKVM using DNS Challenge for Cloudflare
icon: fontawesome/brands/raspberry-pi
---

[PiKVM's Documentation](https://docs.pikvm.org/letsencrypt/){ .md-button .md-button--primary }

## Setup

For setup on the first time, and since I use [Cloudflare](https://www.cloudflare.com/), the '[certbot-dns-cloudflare](https://certbot-dns-cloudflare.readthedocs.io/en/stable/)' package should be installed using pacman. [Pacman](https://wiki.archlinux.org/title/Pacman) being the package manager for [Arch Linux](https://archlinux.org/) based distros, which is what [PiKVM](https://pikvm.org/) uses.

### Install Package

PiKVM also uses a read only file system by default for security reasons.

Enable writes to the file system then install the package.

```bash
rw
```

```bash
pacman -S certbot-dns-cloudflare
```

### Create Configuration

Next is to create the configuration file that certbot will use.

!!! note

    [Here's a link to the Cloudflare dashboard](https://dash.cloudflare.com/) to get the API token. Reference the [certbot docs here](https://certbot-dns-cloudflare.readthedocs.io/en/stable/#credentials). The API token from Cloudflare only needs `Zone:DNS:Edit` permissions. Store it in [OpenBao](../../Applications/cl01tl/openbao).

1.  First make the directory for the configuration files.

    ```bash
    kvmd-pstrun -- mkdir -p /var/lib/kvmd/pst/data/certbot/runroot
    ```

2.  Use the [nano](https://wiki.archlinux.org/title/Nano) file editor to create and edit the file. First open nano at the path.

    ```bash
    kvmd-pstrun -- nano /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```

3.  Then add the Cloudflare API token to the file. ++ctrl++ + X to save and exit nano.

    ```
    # Cloudflare API token used by Certbot
    dns_cloudflare_api_token = <token secret>
    ```

4.  Change the file permissions so that only the owner of the file has access.

    ```bash
    kvmd-pstrun -- chmod 600 /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```

5.  Change the owner to the `kvmd-certbot` user.

    ```bash
    kvmd-pstrun -- chown kvmd-certbot: /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth
    ```

### Generate Certificate

!!! note

    The PiKVM device needs to have port 80 forwarded to it for the generation to work.

Using the configuration made above, generate the certificate with the following command.

```bash
kvmd-certbot certonly \
   --dns-cloudflare \
   --dns-cloudflare-propagation-seconds 60 \
   --dns-cloudflare-credentials /var/lib/kvmd/pst/data/certbot/runroot/.cloudflare.auth \
   --agree-tos \
   -n \
   --email <cloudflare user email> \ # (1)!
   -d pikvm.alexlebens.dev \ # (2)!
   -d dv02kv.alexlebens.dev
```

1. Same email as the Cloudflare account where the API token and DNS name are managed.
2. I use two DNS names, with `dv02kv` being the "device" name and the `pikvm` as a more human-readable alias.

### Install Certificate

Run the following two commands to install the certificate into the web severs. This also restarts the servers to start using the certs right away.

```bash
kvmd-certbot install_nginx pikvm.alexlebens.dev
```

```bash
kvmd-certbot install_vnc pikvm.alexlebens.dev
```

With all edits complete, the file system can be set back to read only.

```bash
ro
```

## Renew Certificate

When the cert expires it has to be renewed, but this is a fairly simple command to run.

!!! note

    Leave the port forwarding off when not needed for security reasons. Before running this command ensure the port forwarding to the device is then re-enabled.

```bash
kvmd-certbot renew --force-renewal
```

### Automatic Renewal

Otherwise if port forwarding is kept on a service can be activated that will renew when the cert gets close to expiration so no need to keep track or do it manually.

1.  Enable read write mode to make changes.

    ```bash
    rw
    ```

2.  Then enable the [Systemd](https://wiki.archlinux.org/title/Systemd) service

    ```bash
    systemctl enable --now kvmd-certbot.timer
    ```

3.  Return to read-only mode.

    ```bash
    ro
    ```
