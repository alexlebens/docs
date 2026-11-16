---
title: Web Image Capture with Send to Webhook & n8n
description: Clip images from any webpage via the Send to Webhook browser extension and automatically upload them to PicPeak through an n8n workflow
icon: material/webhook
---

<h1 align="center">Web Image Capture with Send to Webhook &amp; n8n</h1>

</br>

[Application Docs](../../Applications/cl01tl/picpeak.md){ .md-button }&nbsp;&nbsp;&nbsp;[n8n Docs](../../Applications/cl01tl/n8n.md){ .md-button }

This guide configures an end-to-end web image capture pipeline connecting the [`ejfn/send-to-webhook`](https://github.com/ejfn/send-to-webhook) browser extension, an [n8n](../../Applications/cl01tl/n8n.md) automation workflow, and [PicPeak](../../Applications/cl01tl/picpeak.md). Right-clicking any image or image link in your browser dispatches the URL to `n8n`, which downloads the binary asset over HTTP, normalizes its filename extension, and uploads it into a managed PicPeak gallery stored on Garage S3 Tier B (`b.s3`).

---

## Step 1: Initialize PicPeak, Create Galleries, and Mint an API Key

### 1.1 Sign In on First Boot &amp; Configure Admin SSO

On first boot, retrieve the one-time local Super Admin setup token from the PicPeak pod and finish the initial setup wizard:

```bash
kubectl -n picpeak exec deploy/picpeak -- cat /data/db/SETUP_TOKEN
```

Next, read the `pocket-id-client` credentials generated for PicPeak in OpenBao / Kubernetes and enter them under **Settings -> Privacy &amp; Security -> Single Sign-On (OIDC)**:

```bash
kubectl -n picpeak get secret picpeak-oidc-secret -o go-template='clientId={{ .data.clientId | base64decode }}{{"\n"}}clientSecret={{ .data.clientSecret | base64decode }}{{"\n"}}'
```

- **Issuer URL**: `https://auth.alexlebens.dev`
- **Client ID / Client Secret**: Values from `picpeak-oidc-secret`
- **Scopes**: `openid profile email groups`
- **Roles claim / Mappings**: `groups` (`platform-admin` -> `super_admin`, `user` -> `solo_photographer`)
- Click **Test connection**, save, and enable SSO (optionally enable **Also sign out of the identity provider** since `https://pictures.alexlebens.dev/admin/login` is registered in `callbackUrls`).

### 1.2 Register Reference Mode NFS Galleries and Managed Web Capture Event

1. **Create the Read-Only NFS Reference Galleries**: Because `EXTERNAL_MEDIA_ROOT` is set to `/mnt`, create three galleries using **Reference (In-Place)** source mode pointing at the mounted Synology NFS subdirectories:
    - **Artists**: `/mnt/Artists` (from Synology `/volume1/Storage/Pictures/Artists`)
    - **Museums**: `/mnt/Museums` (from Synology `/volume1/Storage/Pictures/Museums`)
    - **Pictures**: `/mnt/Pictures` (from Synology `/volume1/Share/Pictures`)
      Originals remain untouched on the read-only NFS shares while PicPeak generates and stores thumbnails, lightbox previews, and ZIP caches in the `picpeak-assets` Garage S3 (`b.s3`) bucket.
2. **Create the Managed Web Captures Gallery/Event**: Create a standard **Managed** gallery/event (for example, **Web Captures**) stored directly in S3 (`picpeak-assets`) and note its numeric Event ID (typically `1` if created first).

### 1.3 Mint an Automation API Key

1. Navigate to **Settings -> API Keys** in the PicPeak admin interface.
2. Create a new API key (formatted as `pp_live_...`) with the `read` and `write` scopes enabled.
3. Copy the generated `pp_live_...` token for use in the `n8n` workflow header.

---

## Step 2: Import and Configure the n8n Workflow

Import the workflow below into `https://n8n.alexlebens.dev` (whose `oauth2-proxy` sidecar skips SSO authentication on `/webhook/*` and `/webhook-test/*` paths so browser requests can reach the webhook endpoint directly).

The workflow executes five steps:

1. **Webhook (`POST /webhook/picpeak-upload`)**: Accepts incoming JSON/text payloads from the browser extension.
2. **Parse & Validate Payload (`n8n-nodes-base.code`)**: Handles stringified JSON bodies (sent as `text/plain` under browser `no-cors` rules), checks an optional shared `secret` in the JSON body, extracts `imageUrl` from `payload.url || payload.srcUrl || payload.linkUrl || payload.content`, and resolves `eventId` (falling back to `'1'`).
3. **Download Image (`n8n-nodes-base.httpRequest`)**: Fetches `{{ $json.imageUrl }}` as binary property `data` using browser-compatible `User-Agent` and `Accept` headers with redirects enabled.
4. **Normalize Filename (`n8n-nodes-base.code`)**: Ensures `item.binary.data.fileName` ends with a valid image extension (`jpg`, `png`, `webp`, `gif`, `avif`, `tiff`, `heic`) inferred from `mimeType` so PicPeak accepts query-stringed or extensionless CDN image URLs.
5. **Upload to PicPeak (`n8n-nodes-base.httpRequest`)**: Submits the image internally over cluster DNS via `POST http://picpeak.picpeak:80/api/v1/events/{{ $json.eventId }}/photos` (`multipart/form-data`, binary field `photo`) authenticated with `Authorization: Bearer pp_live_<YOUR_API_KEY>`.

??? abstract "Importable n8n Workflow JSON (picpeak-send-to-webhook.json)"

    ```json
    {
      "name": "PicPeak Web Image Capture",
      "nodes": [
        {
          "parameters": {
            "httpMethod": "POST",
            "path": "picpeak-upload",
            "responseMode": "onReceived",
            "options": {}
          },
          "id": "a1b2c3d4-0001-4000-8000-000000000001",
          "name": "Webhook",
          "type": "n8n-nodes-base.webhook",
          "typeVersion": 2,
          "position": [240, 300],
          "webhookId": "picpeak-upload"
        },
        {
          "parameters": {
            "jsCode": "const raw = $input.first().json.body ?? $input.first().json;\nlet payload = raw;\nif (typeof raw === 'string') {\n  try {\n    payload = JSON.parse(raw);\n  } catch {\n    payload = { content: raw };\n  }\n}\n\nconst expectedSecret = '<YOUR_SHARED_WEBHOOK_SECRET>';\nif (expectedSecret && expectedSecret !== '<YOUR_SHARED_WEBHOOK_SECRET>' && payload.secret !== expectedSecret) {\n  throw new Error('Unauthorized webhook secret');\n}\n\nconst imageUrl = payload.url || payload.srcUrl || payload.linkUrl || payload.content;\nif (!imageUrl || !/^https?:\\/\\//i.test(String(imageUrl).trim())) {\n  throw new Error('Missing or invalid image URL in webhook payload');\n}\n\nconst eventId = String(payload.eventId || '1').replace(/[^0-9]/g, '') || '1';\n\nreturn [\n  {\n    json: {\n      imageUrl: String(imageUrl).trim(),\n      pageUrl: payload.pageUrl ? String(payload.pageUrl) : '',\n      eventId,\n    },\n  },\n];"
          },
          "id": "a1b2c3d4-0002-4000-8000-000000000002",
          "name": "Parse & Validate Payload",
          "type": "n8n-nodes-base.code",
          "typeVersion": 2,
          "position": [480, 300]
        },
        {
          "parameters": {
            "method": "GET",
            "url": "={{ $json.imageUrl }}",
            "sendHeaders": true,
            "headerParameters": {
              "parameters": [
                {
                  "name": "User-Agent",
                  "value": "Mozilla/5.0 (compatible; n8n-picpeak-capture/1.0)"
                },
                {
                  "name": "Accept",
                  "value": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
                }
              ]
            },
            "options": {
              "redirect": {
                "redirect": {
                  "followRedirects": true
                }
              },
              "response": {
                "response": {
                  "responseFormat": "file",
                  "outputPropertyName": "data"
                }
              }
            }
          },
          "id": "a1b2c3d4-0003-4000-8000-000000000003",
          "name": "Download Image",
          "type": "n8n-nodes-base.httpRequest",
          "typeVersion": 4.2,
          "position": [720, 300]
        },
        {
          "parameters": {
            "jsCode": "const extByMime = {\n  'image/jpeg': 'jpg',\n  'image/jpg': 'jpg',\n  'image/png': 'png',\n  'image/webp': 'webp',\n  'image/gif': 'gif',\n  'image/avif': 'avif',\n  'image/tiff': 'tiff',\n  'image/heic': 'heic',\n};\nconst allowedExt = new Set(Object.values(extByMime));\n\nreturn $input.all().map((item) => {\n  const bin = item.binary?.data;\n  if (!bin) {\n    throw new Error('No binary image payload received');\n  }\n  const mime = String(bin.mimeType || '').split(';')[0].trim().toLowerCase();\n  const inferredExt = extByMime[mime] || 'jpg';\n  const rawName = (bin.fileName || 'capture').split('?')[0];\n  const currentExt = rawName.includes('.') ? rawName.split('.').pop().toLowerCase() : '';\n  if (!allowedExt.has(currentExt)) {\n    const stem = (rawName.replace(/\\.[^.]+$/, '') || 'capture').replace(/[^a-zA-Z0-9_-]/g, '_');\n    bin.fileName = `${stem}.${inferredExt}`;\n  }\n  return item;\n});"
          },
          "id": "a1b2c3d4-0004-4000-8000-000000000004",
          "name": "Normalize Filename",
          "type": "n8n-nodes-base.code",
          "typeVersion": 2,
          "position": [960, 300]
        },
        {
          "parameters": {
            "method": "POST",
            "url": "=http://picpeak.picpeak:80/api/v1/events/{{ $json.eventId }}/photos",
            "sendHeaders": true,
            "headerParameters": {
              "parameters": [
                {
                  "name": "Authorization",
                  "value": "Bearer pp_live_<YOUR_API_KEY>"
                }
              ]
            },
            "sendBody": true,
            "contentType": "multipart-form-data",
            "bodyParameters": {
              "parameters": [
                {
                  "parameterType": "formBinaryData",
                  "name": "photo",
                  "inputDataFieldName": "data"
                }
              ]
            },
            "options": {}
          },
          "id": "a1b2c3d4-0005-4000-8000-000000000005",
          "name": "Upload to PicPeak",
          "type": "n8n-nodes-base.httpRequest",
          "typeVersion": 4.2,
          "position": [1200, 300]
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
                "node": "Download Image",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Download Image": {
          "main": [
            [
              {
                "node": "Normalize Filename",
                "type": "main",
                "index": 0
              }
            ]
          ]
        },
        "Normalize Filename": {
          "main": [
            [
              {
                "node": "Upload to PicPeak",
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

1. Replace `<YOUR_SHARED_WEBHOOK_SECRET>` in **Parse & Validate Payload** with a random shared secret string.
2. Replace `pp_live_<YOUR_API_KEY>` in **Upload to PicPeak** with the API key minted in Step 1.3.
3. Toggle the workflow to **Active** so `/webhook/picpeak-upload` listens continuously.

---

## Step 3: Configure the `ejfn/send-to-webhook` Browser Extension

Install the [`ejfn/send-to-webhook`](https://github.com/ejfn/send-to-webhook) extension and add a webhook recipe with these settings:

| Setting                 | Value                                               | Notes                                                                   |
| ----------------------- | --------------------------------------------------- | ----------------------------------------------------------------------- |
| **Method**              | `POST`                                              | Matches the n8n Webhook node                                            |
| **Webhook URL**         | `https://n8n.alexlebens.dev/webhook/picpeak-upload` | Bypasses `oauth2-proxy` via `/webhook/*` allowlist                      |
| **Target URL Patterns** | `https://*/*`, `http://*/*`                         | Required so right-click menus appear on `"image"` and `"link"` elements |
| **Body**                | JSON (see below)                                    | Holds `url`, `pageUrl`, `eventId`, and `secret`                         |

Use the following JSON request body template in the extension configuration:

```json
{
    "url": "{{content}}",
    "pageUrl": "{{pageUrl}}",
    "eventId": "1",
    "secret": "<YOUR_SHARED_WEBHOOK_SECRET>"
}
```

!!! note "Why `secret` and `eventId` Belong in the JSON Body (and Why `Target URL Patterns` Is Required)"

    - **`mode: 'no-cors'` Request Behavior**: Inside `src/background.ts`, `send-to-webhook` dispatches requests with `fetch(url, { mode: 'no-cors' })`. Browsers strip non-safelisted HTTP headers (including `Authorization` or custom `X-*` headers) and rewrite the `Content-Type` to `text/plain;charset=UTF-8`. Passing `secret` and `eventId` inside the JSON body avoids header stripping while letting `Parse & Validate Payload` authenticate requests reliably.
    - **`Target URL Patterns` Gate**: `send-to-webhook` only registers browser context menus for `"image"` and `"link"` contexts when `targetUrlPatterns` is non-empty (falling back to `"selection"` and `"page"` only if omitted). Including both `https://*/*` and `http://*/*` ensures the right-click action works directly on images across all sites.

---

## Step 4: Verification

1. **Test the n8n Webhook with `curl`**:

    ```bash
    curl -sS -X POST https://n8n.alexlebens.dev/webhook/picpeak-upload \
      -H "Content-Type: text/plain;charset=UTF-8" \
      -d '{"url":"https://raw.githubusercontent.com/PicPeak/picpeak/main/docs/picpeak-logo.png","eventId":"1","secret":"<YOUR_SHARED_WEBHOOK_SECRET>"}'
    ```

2. **Test from the Browser**: Right-click any web image -> choose your configured **Send to Webhook** menu entry -> verify the execution succeeds in `n8n` and the image appears inside the target PicPeak gallery.
