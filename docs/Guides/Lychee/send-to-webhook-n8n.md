---
title: Web Image Capture with Send to Webhook & n8n
description: Clip images from any webpage via the Send to Webhook browser extension and import them into Lychee through an n8n workflow
icon: material/webhook
---

<h1 align="center">Web Image Capture with Send to Webhook &amp; n8n</h1>

</br>

[Application Docs](../../Applications/cl01tl/lychee.md){ .md-button }&nbsp;&nbsp;&nbsp;[n8n Docs](../../Applications/cl01tl/n8n.md){ .md-button }

This guide configures an end-to-end web image capture pipeline connecting the [`ejfn/send-to-webhook`](https://github.com/ejfn/send-to-webhook) browser extension, an [n8n](../../Applications/cl01tl/n8n.md) automation workflow, and [Lychee](../../Applications/cl01tl/lychee.md). Right-clicking any image or image link in your browser dispatches the URL to `n8n`, which forwards it directly to Lychee's `Photo::fromUrl` API endpoint for ingestion into Garage S3 Tier B (`b.s3`).

---

## Step 1: Initialize Lychee, Sync NFS Folders, and Mint an API Token

### 1.1 Sign In &amp; Bind Pocket ID

1. Open `https://pictures.alexlebens.dev` and create the initial admin user.
2. Sign in with **Pocket ID** (`AlexAuth`) or link your existing admin user to Pocket ID under **Profile / Settings**.
3. _(Optional)_ Once Pocket ID login is verified, set `DISABLE_BASIC_AUTH: "true"` in `values.yaml` so authentication is restricted to Pocket ID OIDC and Bearer API tokens.

### 1.2 Sync the Read-Only Synology NFS Directories In-Place

Lychee mounts `/volume1/Storage/Pictures/Artists`, `/volume1/Storage/Pictures/Museums`, and `/volume1/Share/Pictures` read-only at `/mnt/Artists`, `/mnt/Museums`, and `/mnt/Pictures`. Run `lychee:sync` with `--import_via_symlink=1` to mirror the directory trees into nested Lychee albums without copying originals off NFS:

```bash
kubectl -n lychee exec deploy/lychee -c main -- \
    php artisan lychee:sync /mnt/Artists /mnt/Museums /mnt/Pictures \
    --import_via_symlink=1 --skip_duplicates=1
```

Lychee leaves the source files untouched on Synology NFS while generating thumbnails and size variants into the `lychee-assets` Garage S3 (`b.s3`) bucket via the background queue worker.

### 1.3 Create a Target Album &amp; Mint an API Token

1. Create an album in Lychee for clipped web images (for example, **Web Captures**) and copy its `album_id` from the browser URL (`/gallery/<ALBUM_ID>`). Leave `albumId` empty (`null`) if you prefer incoming captures to land in **Unsorted**.
2. Open your Lychee user **Profile -> Token** and generate a Bearer API token.

---

## Step 2: Import and Configure the n8n Workflow

Import the workflow below into `https://n8n.alexlebens.dev` (whose `oauth2-proxy` sidecar skips SSO authentication on `/webhook/*` and `/webhook-test/*` paths):

1. **Webhook (`POST /webhook/lychee-upload`)**: Accepts incoming payloads from `ejfn/send-to-webhook`.
2. **Parse &amp; Validate Payload (`n8n-nodes-base.code`)**: Parses stringified JSON bodies (sent as `text/plain` under browser `no-cors` rules), validates the optional shared `secret`, extracts `imageUrl` from `payload.url || payload.srcUrl || payload.linkUrl || payload.content`, and resolves `albumId` (defaulting to `null`).
3. **Import URL to Lychee (`n8n-nodes-base.httpRequest`)**: Calls `POST http://lychee.lychee:80/api/v2/Photo::fromUrl` with `Authorization: Bearer <YOUR_LYCHEE_TOKEN>` and JSON body `{"album_id": $json.albumId, "urls": [$json.imageUrl]}`. Lychee fetches the image server-side, generates variants asynchronously via Valkey + the `worker` container, and stores them on `b.s3`.

??? abstract "Importable n8n Workflow JSON (lychee-send-to-webhook.json)"

    ```json
    {
      "name": "Lychee Web Image Capture",
      "nodes": [
        {
          "parameters": {
            "httpMethod": "POST",
            "path": "lychee-upload",
            "responseMode": "onReceived",
            "options": {}
          },
          "id": "b1c2d3e4-0001-4000-8000-000000000001",
          "name": "Webhook",
          "type": "n8n-nodes-base.webhook",
          "typeVersion": 2,
          "position": [240, 300],
          "webhookId": "lychee-upload"
        },
        {
          "parameters": {
            "jsCode": "const raw = $input.first().json.body ?? $input.first().json;\nlet payload = raw;\nif (typeof raw === 'string') {\n  try {\n    payload = JSON.parse(raw);\n  } catch {\n    payload = { content: raw };\n  }\n}\n\nconst expectedSecret = '<YOUR_SHARED_WEBHOOK_SECRET>';\nif (expectedSecret && expectedSecret !== '<YOUR_SHARED_WEBHOOK_SECRET>' && payload.secret !== expectedSecret) {\n  throw new Error('Unauthorized webhook secret');\n}\n\nconst imageUrl = payload.url || payload.srcUrl || payload.linkUrl || payload.content;\nif (!imageUrl || !/^https?:\\/\\//i.test(String(imageUrl).trim())) {\n  throw new Error('Missing or invalid image URL in webhook payload');\n}\n\nconst rawAlbumId = payload.albumId ? String(payload.albumId).trim() : '';\nconst albumId = rawAlbumId && rawAlbumId !== '<ALBUM_ID>' ? rawAlbumId : null;\n\nreturn [\n  {\n    json: {\n      imageUrl: String(imageUrl).trim(),\n      pageUrl: payload.pageUrl ? String(payload.pageUrl) : '',\n      albumId,\n    },\n  },\n];"
          },
          "id": "b1c2d3e4-0002-4000-8000-000000000002",
          "name": "Parse & Validate Payload",
          "type": "n8n-nodes-base.code",
          "typeVersion": 2,
          "position": [500, 300]
        },
        {
          "parameters": {
            "method": "POST",
            "url": "http://lychee.lychee:80/api/v2/Photo::fromUrl",
            "sendHeaders": true,
            "headerParameters": {
              "parameters": [
                {
                  "name": "Authorization",
                  "value": "Bearer <YOUR_LYCHEE_TOKEN>"
                },
                {
                  "name": "Accept",
                  "value": "application/json"
                }
              ]
            },
            "sendBody": true,
            "specifyBody": "json",
            "jsonBody": "={{ JSON.stringify({ album_id: $json.albumId, urls: [$json.imageUrl] }) }}",
            "options": {}
          },
          "id": "b1c2d3e4-0003-4000-8000-000000000003",
          "name": "Import URL to Lychee",
          "type": "n8n-nodes-base.httpRequest",
          "typeVersion": 4.2,
          "position": [760, 300]
        }
      ],
      "connections": {
        "Webhook": {
          "main": [
            [
              {
                "node": "Parse & Validate Payload",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Parse & Validate Payload": {
          "main": [
            [
              {
                "node": "Import URL to Lychee",
                "type": "main",
                "index": 0
              }
            ]
          ]
        }
      },
      "active": false,
      "settings": {
        "executionOrder": "v1"
      }
    }
    ```

After importing:

1. Replace `<YOUR_SHARED_WEBHOOK_SECRET>` in **Parse &amp; Validate Payload** with a random shared secret.
2. Replace `<YOUR_LYCHEE_TOKEN>` in **Import URL to Lychee** with the API token from Step 1.3.
3. Toggle the workflow to **Active**.

---

## Step 3: Configure the `ejfn/send-to-webhook` Browser Extension

Install [`ejfn/send-to-webhook`](https://github.com/ejfn/send-to-webhook) and add a webhook recipe with these settings:

| Setting                 | Value                                              | Notes                                                                   |
| ----------------------- | -------------------------------------------------- | ----------------------------------------------------------------------- |
| **Method**              | `POST`                                             | Matches the n8n Webhook node                                            |
| **Webhook URL**         | `https://n8n.alexlebens.dev/webhook/lychee-upload` | Bypasses `oauth2-proxy` via `/webhook/*` allowlist                      |
| **Target URL Patterns** | `https://*/*`, `http://*/*`                        | Required so right-click menus appear on `"image"` and `"link"` elements |
| **Body**                | JSON (see below)                                   | Holds `url`, `pageUrl`, `albumId`, and `secret`                         |

```json
{
    "url": "{{content}}",
    "pageUrl": "{{pageUrl}}",
    "albumId": "<ALBUM_ID>",
    "secret": "<YOUR_SHARED_WEBHOOK_SECRET>"
}
```

!!! note "Why `secret` and `albumId` Belong in the JSON Body (and Why `Target URL Patterns` Is Required)"

    - **`mode: 'no-cors'` Request Behavior**: Inside `src/background.ts`, `send-to-webhook` dispatches requests with `fetch(url, { mode: 'no-cors' })`. Browsers strip non-safelisted HTTP headers (including `Authorization` or custom `X-*` headers) and rewrite `Content-Type` to `text/plain;charset=UTF-8`. Passing `secret` and `albumId` inside the JSON body avoids header stripping while letting `Parse & Validate Payload` authenticate requests reliably.
    - **`Target URL Patterns` Gate**: `send-to-webhook` only registers browser context menus for `"image"` and `"link"` contexts when `targetUrlPatterns` is non-empty (falling back to `"selection"` and `"page"` only if omitted). Including both `https://*/*` and `http://*/*` ensures the right-click action works directly on images across all sites.

---

## Step 4: Verification

1. **Test the n8n Webhook with `curl`**:

    ```bash
    curl -sS -X POST https://n8n.alexlebens.dev/webhook/lychee-upload \
        -H "Content-Type: text/plain;charset=UTF-8" \
        -d '{"url":"https://raw.githubusercontent.com/LycheeOrg/Lychee/master/public/img/logo4.svg","albumId":"","secret":"<YOUR_SHARED_WEBHOOK_SECRET>"}'
    ```

2. **Test from the Browser**: Right-click any web image -> choose your configured **Send to Webhook** menu entry -> verify the execution succeeds in `n8n` and the image appears in your target Lychee album.
