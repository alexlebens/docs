---
title: OpenBao SSH Certificate Authority
description: Steps followed to enable using OpenBao as a CA for ssh login
icon: simple/openbao
---

[OpenBao's Documentation ](https://openbao.org/docs/secrets/ssh/signed-ssh-certificates/){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Application Docs](../../Applications/cl01tl/openbao){ .md-button }

## Setup

This guide assumes a running OpenBao instance along with permissions setup for your user to enable the service and create roles.

### Enable the SSH CA

I followed the defaults mostly in the docs, reference the above link for details.

1.  Start with enabling the mount.

    ```bash
    bao secrets enable -path=ssh-client-signer ssh
    ```

2.  Generate a key. This will be used only for signing and not for client authentication. Keep it in a secure location, rename the path the key will be written to.

    ```bash
    ssh-keygen -t rsa -C "<email address>"
    ```

3.  Add the above signing key.

    ```bash
    bao write ssh-client-signer/config/ca private_key="..." public_key="..."
    ```

### Create Client Role and Key

Once the above is complete, create a role to use to sign your own client cert. I used my common username and configurations.

```bash
bao write ssh-client-signer/roles/<name> -<<"EOH"
{
  "algorithm_signer": "rsa-sha2-256",
  "allow_user_certificates": true,
  "allowed_users": "*",
  "allowed_extensions": "permit-pty,permit-port-forwarding",
  "default_extensions": {
    "permit-pty": ""
  },
  "key_type": "ca",
  "default_user": "<user name>",
  "ttl": "30m0s"
}
EOH
```

### Create Client Key

Generate the ssh key to use to authenticate to your hosts. This is the one to keep in your home dir, `~/.ssh`.

```bash
ssh-keygen -t ecdsa -b 521 -C "<email address>"
```

### Configure SSH to use the Key and Cert

Ssh will default to using the cert when using a matching name like `id_ecdsa_521_host-cert.pub` as shown in the renewal certificate section later.

The User should be the username that is on the host that you want to log into with, and it should be used as the _default_user_ in the role created earlier.

Set the IdentityFile to your user key that has been generated.

```ssh
Host ps08rp
    Hostname 10.232.1.51
    User <user name>
    IdentityFile ~/.ssh/id_ecdsa_521_host
```

## Operations

### Prepare Target Host

1.  Download the public cert from the endpoint of your OpenBao instance.

    ```bash
    curl -o /etc/ssh/trusted-user-ca-keys.pem https://<openbao endpoint>/v1/ssh-client-signer/public_key
    ```

2.  Edit the sshd config on the host. I use nano as my editor for these simple edits.

    ```bash
    nano /etc/ssh/sshd_config
    ```

3.  Add this option to the very bottom of the file.

    ```
    TrustedUserCAKeys /etc/ssh/trusted-user-ca-keys.pem
    ```

4.  ++ctrl++ + X to save and then exit nano.

!!! note

    This step is currently manual as I have few hosts that I need ssh for. The most common tool for automation would be [Ansible](https://github.com/ansible/ansible). But this would only be useful for my RaspberyPis and I plan to migrate those to [Talos](../../Applications/cl01tl/talos) and Kubernetes in the future.

### Renew Client Certificate

Sign the client cert, on your computer, with the OpenBao CA.

> [!TIP]
> For automated, non-browser renewal across both `cl01tl` and `cl02tl` with Keychain AppRole credentials and failover, see [OpenBao CLI Multi-Cluster Authentication](./bao-cli-auth.md) (`boar` and `bao-login`).

```bash
bao write -field=signed_key ssh-client-signer/sign/<role> public_key=@$HOME/.ssh/id_ecdsa_521_host.pub > ~/.ssh/id_ecdsa_521_host-cert.pub
```

I added the following to my [.zshrc](https://zsh.sourceforge.io/) to make this easier. Now I just run "bao-renew" before I need to ssh.

```bash
# OpenBao
export BAO_ADDR="https://bao.alexlebens.dev"
alias bao-renew='bao write -field=signed_key ssh-client-signer/sign/<role> public_key=@$HOME/.ssh/id_ecdsa_521_host.pub > ~/.ssh/id_ecdsa_521_host-cert.pub'
```

### View Cert Details

For troubleshooting purposes or clarification use the follow to inspect the cert.

```bash
ssh-keygen -Lf ~/.ssh/id_ecdsa_521_host-cert.pub
```
