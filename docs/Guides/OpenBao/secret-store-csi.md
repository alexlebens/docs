---
title: Using Secret Store CSI with OpenBao
description: Mounting secrets inside pods using Secret Store CSI driver and OpenBao
icon: simple/openbao
---

[OpenBao's Documentation ](https://openbao.org/docs/secrets/kubernetes/){ .md-button .md-button--primary }&nbsp;&nbsp;&nbsp;[Application Docs](../../Applications/cl01tl/openbao){ .md-button }

!!! note

    This guide assumes both Secrets Store CSI and OpenBao are installed and working. Also, the Kubernetes auth method is enabled. I wrote a post [here](https://www.alexlebens.dev/blog/openbao-migration/) that detailed my steps to set these up.

!!! warning

    I found is that the mount directory should be empty. There are issues when mounting a specific file into a directory that is already populated. For common uses, such as config files, use an env variable to change that path.

## Secret Provider Class

This template is used to create the volume and retrieve the secret from OpenBao. It should be added alongside the application. In my case in the Helm Chart for the application.

```yaml
apiVersion: secrets-store.csi.x-k8s.io/v1
kind: SecretProviderClass
metadata:
    name: web-config-secret
    namespace: { { .Release.Namespace } }
    labels:
        app.kubernetes.io/name: web-config-secret
        app.kubernetes.io/instance: { { .Release.Name } }
        app.kubernetes.io/part-of: { { .Release.Name } }
spec:
    provider: openbao
    parameters:
        baoAddress: 'http://openbao-internal.openbao:8200' # (1)!
        roleName: web # (2)!
        objects: | # (3)!
            - objectName: config.yaml
              secretPath: secret/data/web/config
              secretKey: config.yaml
```

1.  **baoAddress** should point to the internal service
2.  **roleName** is created in the next step
3.  **secret path** should include the name of the secret store and _data_ if it's a v2 kv engine.

## Role

The Pod where this secret is getting mounted should have a ServiceAccount that will use the role to retrieve the secret. It only needs read access to the secret path. I created a policy called 'reader' for this.

```bash
bao write auth/kubernetes/role/web \ # (1)!
    bound_service_account_names=web \
    bound_service_account_namespaces=web \
    policies=reader \ # (2)!
    ttl=20m
```

1. This is the **roleName** referenced above
2. A **Read Only** policy

## Mount

I frequently use the [app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template) common chart and the following is how to mount the secret using that. This needs to use the custom type to define the spec.

```yaml
persistence:
    web-config:
        type: custom
        volumeSpec:
            csi:
                driver: secrets-store.csi.k8s.io
                readOnly: true
                volumeAttributes:
                    secretProviderClass: web-config-secret # (1)!
        advancedMounts:
            main:
                main:
                    - path: /config/config.yaml
                      readOnly: true
                      mountPropagation: None
                      subPath: config.yaml
```

1. This is the **SecretProviderClass** from the beginning
