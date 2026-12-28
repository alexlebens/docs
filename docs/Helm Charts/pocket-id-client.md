---
title: pocket-id-client
description: Declarative OIDC client management for Pocket ID supporting OAuth2-Proxy sidecars and native OIDC apps.
icon: material/account-key
---

<h1 align="center">pocket-id-client</h1>

<figure markdown="span">
  ![Pocket ID Logo](/images/logos/auth.svg){ width="200" loading=lazy .no-image-shadow }
  <figcaption>Declarative OIDC client management for Pocket ID via Kubernetes Custom Resources.</figcaption>
</figure>

<div align="center">
  <a href="https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client" class="md-button md-button--primary">Chart Source</a>
  <a href="https://pocket-id.org" class="md-button">Pocket ID</a>
  <a href="../Applications/cl01tl/pocket-id-operator.md" class="md-button">Pocket ID Operator Doc</a>
</div>

</br>

## Overview

The `pocket-id-client` chart provides declarative management of OpenID Connect (OIDC) client registrations in [Pocket ID](https://pocket-id.org) using the `PocketIDOIDCClient` Custom Resource Definition (CRD) from the [pocket-id-operator](https://github.com/pocket-id/pocket-id-operator).

Instead of manually clicking through a web UI to register redirect URIs, generate secrets, and copy client IDs between systems, this chart automates the entire lifecycle directly in GitOps:

1. Provisions the `PocketIDOIDCClient` CRD in your application's namespace.
2. Generates a deterministic UUID for the client ID (or allows setting a fixed UUID).
3. Configures an `ExternalSecret` to fetch or sync client secrets securely with OpenBao.
4. Automatically assigns application icons using the [selfhst/icons](https://github.com/selfhst/icons) library so the app renders cleanly in the Pocket ID dashboard.

---

## Operating Modes

The chart supports three deployment architectures controlled by the `mode` setting:

### 1. `oauth` Mode (Default - OAuth2-Proxy Pattern)

Designed for applications that do not have native OIDC support (e.g., BentoPDF, DoneTick, static dashboards) and are placed behind an [OAuth2-Proxy](https://oauth2-proxy.github.io/oauth2-proxy/) reverse proxy sidecar.

- Automatically derives the callback URL as `https://<namespace>.<domain>/oauth2/callback`.
- Sets default secret keys matching standard OAuth2-Proxy environment variables (`OAUTH2_PROXY_CLIENT_ID`, `OAUTH2_PROXY_CLIENT_SECRET`).
- Automatically pulls the issuer URL from OpenBao (`issuerConfigPath`).

### 2. `oidc` Mode (Native OIDC Pattern)

Designed for modern web applications that natively implement OIDC authentication (e.g., Gitea, Immich, Paperless-ngx, Grafana).

- Allows explicit definition of application callback URLs (`client.callbackUrls`).
- Generates standard Kubernetes secrets containing `clientID` and `clientSecret` keys for application consumption.
- Supports additional custom secret data entries (`externalSecret.extraData`).

### 3. `m2m` Mode (Machine-to-Machine / `client_credentials` Pattern)

Designed for non-interactive services such as monitoring probers (e.g., Blackbox Exporter), CI jobs, or automation workflows that fetch short-lived OAuth2 tokens via `grant_type=client_credentials`.

- Omits interactive-only fields (`launchUrl`, `callbackUrls`, `allowedUserGroups`, and default `logo` unless explicitly configured).
- Forces `pkceEnabled: false` (confidential client).
- Grants scoped API access via `client.apiAccess` (targeting a `PocketIDAPI` CR or Pocket ID's built-in API).
- Reuses the `oidc`-style `ExternalSecret` layout (`clientId` and `clientSecret` in `<release>-oidc-secret`).

---

## Configuration Reference

### Core Client Settings

| Parameter                         | Type    | Default                 | Description                                                                                           |
| :-------------------------------- | :------ | :---------------------- | :---------------------------------------------------------------------------------------------------- |
| `mode`                            | string  | `"oauth"`               | Architecture pattern: `"oauth"`, `"oidc"`, or `"m2m"`.                                                |
| `client.displayName`              | string  | `""`                    | User-friendly title displayed in Pocket ID dashboard. Defaults to Title Case of release name.         |
| `client.notes`                    | string  | `""`                    | Notes shown on the client in Pocket ID (`spec.notes` in `pocket-id-operator` v1.0.0+).                |
| `client.description`              | string  | `""`                    | Deprecated alias for `client.notes` (kept as fallback for existing values).                           |
| `client.clientID`                 | string  | `""`                    | Client UUID. If empty, deterministically generated from release name and namespace.                   |
| `client.launchUrl`                | string  | `""`                    | App homepage URL. Defaults to `https://<namespace>.<domain>`.                                         |
| `client.callbackUrls`             | list    | `[]`                    | List of allowed redirect URIs. Auto-generated in `oauth` mode; required in `oidc` mode.               |
| `client.isPublic`                 | boolean | `false`                 | Mark as a public client (PKCE without a client secret; omits `clientSecretRef` and `ExternalSecret`). |
| `client.pkceEnabled`              | boolean | `true`                  | Enforce Proof Key for Code Exchange (PKCE).                                                           |
| `client.skipConsent`              | boolean | `true`                  | Skip user consent approval prompt upon login.                                                         |
| `client.requiresReauthentication` | boolean | `false`                 | Require users to re-authenticate with their passkey even with an active Pocket ID session.            |
| `client.allowedUserGroups`        | list    | `[{"name":"user",...}]` | Pocket ID groups authorized to access this client (omitted in `m2m` mode).                            |
| `client.apiAccess`                | list    | `[]`                    | API access grants (`client_credentials` or delegated access on a `PocketIDAPI` or built-in API).      |

### Logo & Dashboard Branding

| Parameter                     | Type    | Default | Description                                                                              |
| :---------------------------- | :------ | :------ | :--------------------------------------------------------------------------------------- |
| `client.logo.enabled`         | boolean | `true`  | Render application logo in Pocket ID dashboard.                                          |
| `client.logo.selfhstLogoName` | string  | `""`    | Icon slug from `selfhst/icons` (e.g. `sonarr`, `tube-archivist`). Defaults to namespace. |
| `client.logo.selfhstDarkLogo` | boolean | `false` | Automatically append `-light` for dark mode variants.                                    |
| `client.logo.logoUrl`         | string  | `""`    | Explicit custom image URL (overrides `selfhstLogoName`).                                 |

### ExternalSecrets & OpenBao

| Parameter                         | Type    | Default                    | Description                                                             |
| :-------------------------------- | :------ | :------------------------- | :---------------------------------------------------------------------- |
| `externalSecret.enabled`          | boolean | `true`                     | Create an `ExternalSecret` resource for client credentials.             |
| `externalSecret.storeName`        | string  | `"openbao"`                | Target `ClusterSecretStore` name.                                       |
| `externalSecret.secretPathPrefix` | string  | `"/cl01tl/pocket-id/oidc"` | Path prefix in OpenBao. Generates `<prefix>/<namespace>`.               |
| `externalSecret.secretName`       | string  | `""`                       | Override Kubernetes Secret name. Defaults to `common-helpers` standard. |

---

## Examples

### 1. OAuth2-Proxy Sidecar Application (`mode: oauth`)

Standard configuration for securing an application like [BentoPDF](../Applications/cl01tl/bentopdf.md) or [DoneTick](../Applications/cl01tl/donetick.md) behind OAuth2-Proxy:

```yaml
# values.yaml
mode: oauth

client:
    displayName: 'BentoPDF'
    description: 'Privacy-first client-side PDF toolkit'
    clientID: '42E8BB2A-F67C-4AA5-8A4C-D8317AEE10AE'
    logo:
        selfhstLogoName: 'bentopdf'
```

The chart automatically generates:

- Redirect URI: `https://bentopdf.alexlebens.dev/oauth2/callback`
- Secret: `bentopdf-oauth-proxy` containing `OAUTH2_PROXY_CLIENT_ID` and `OAUTH2_PROXY_CLIENT_SECRET` retrieved from OpenBao.

### 2. Native OIDC Application (`mode: oidc`)

Configuration for an application with built-in OIDC support:

```yaml
# values.yaml
mode: oidc

client:
    displayName: 'Immich'
    description: 'Self-hosted photo and video management'
    launchUrl: 'https://photos.alexlebens.dev'
    callbackUrls:
        - 'https://photos.alexlebens.dev/auth/login'
        - 'https://photos.alexlebens.dev/user-settings'
        - 'app.immich:///oauth-callback'
    pkceEnabled: true
    skipConsent: true
    logo:
        selfhstLogoName: 'immich'

externalSecret:
    secretPath: '/cl01tl/pocket-id/oidc/immich'
    extraData:
        - secretKey: OIDC_SCOPE
          remoteRef:
              key: /cl01tl/pocket-id/oidc/immich
              property: scope
```

### 3. Public PKCE OIDC Application (`mode: oidc`, `client.isPublic: true`)

Configuration for a public OIDC client (such as [Kargo](../Applications/cl01tl/kargo.md)) that uses PKCE without a client secret:

```yaml
# values.yaml
mode: oidc

client:
    displayName: 'Kargo'
    description: 'Application lifecycle orchestration and GitOps promotion platform for Kubernetes.'
    isPublic: true
    pkceEnabled: true
    callbackUrls:
        - 'https://kargo.alexlebens.dev/login'
        - 'http://localhost/auth/callback'
    allowedUserGroups:
        - name: platform-admin
          namespace: pocket-id-operator
```

When `client.isPublic` is `true`, `spec.isPublic: true` is set on the `PocketIDOIDCClient`, `spec.clientSecretRef` is omitted, and no `ExternalSecret` is created.

---

## Testing

The chart ships `helm-unittest` suites in `charts/pocket-id-client/tests/` and a `values.schema.json` that validates value types and enumerations. CI also renders the `ci/*.yaml` scenarios for each mode. Run everything with `mise run check-chart pocket-id-client` from `helm-charts/`.

---

## Sources & References

- **Chart Repository:** [charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
- **Pocket ID:** [pocket-id.org](https://pocket-id.org)
- **Pocket ID Operator:** [github.com/pocket-id/pocket-id-operator](https://github.com/pocket-id/pocket-id-operator)
- **Selfh.st Icons:** [github.com/selfhst/icons](https://github.com/selfhst/icons)
- **Library Dependency:** [common-helpers](./common-helpers.md)
