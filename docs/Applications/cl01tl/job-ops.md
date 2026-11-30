---
title: Job Ops
description: >-
    Self-hosted job application management, AI fit scoring, and CV tailoring pipeline.
icon: material/briefcase-search
---

<h1 align="center">Job Ops</h1>

<figure markdown="span">
  ![Job Ops](/images/logos/kubernetes.webp){ width="300" .no-image-shadow }
  <figcaption>Self-hosted job application management and pipeline tool.</figcaption>
</figure>

<div align="center">
  <a href="https://job-ops.alexlebens.dev" class="md-button md-button--app">Job Ops</a>
</div>

</br>

## Notes

Job Ops streamlines job hunting by aggregating listings, scoring job fit with AI, tailoring resumes via Reactive Resume, and tracking application status updates from Gmail.

### Key Features

- **AI Fit Scoring & Tailoring:** Connected to the cluster's [AI Gateway](ai-gateway.md) (`http://ai-gateway.ai-gateway:8080/v1`) using the `openai_compatible` provider (`gemma4:12b`) and the shared homelab virtual key.
- **Reactive Resume Integration:** Connects to [Reactive Resume](reactive-resume.md) (`http://reactive-resume.reactive-resume:80`) using `RXRESUME_URL` and `RXRESUME_API_KEY` from OpenBao (`/cl01tl/job-ops/config`).
- **Gmail Tracking Inbox:** Configured with `GMAIL_OAUTH_CLIENT_ID`, `GMAIL_OAUTH_CLIENT_SECRET`, and `GMAIL_OAUTH_REDIRECT_URI` (`https://job-ops.alexlebens.dev/oauth/gmail/callback`) synced from OpenBao (`/cl01tl/job-ops/config`).
- **Authentication:** Protected with native OpenID Connect SSO via [Pocket ID](pocket-id-operator.md) (`https://job-ops.alexlebens.dev/sso/callback/oidc`).
- **Storage:** SQLite database and generated PDFs are persisted on a 5Gi `ceph-block` PVC (`/app/data`) backed up by VolSync.

## Deployed Resources

| Component              | Details                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Compute (Requests)** | `50m` CPU / `500Mi` Memory                               |
| **Storage Requested**  | 5Gi Total &mdash; `5Gi` (ceph-block)                     |
| **Connectivity**       | HTTPRoute via traefik-gateway (`job-ops.alexlebens.dev`) |
| **Authentication**     | Pocket ID (OIDC SSO)                                     |
| **Observability**      | Blackbox Probe                                           |

## Schedules & Backups

| Job Type        | Schedule      |
| --------------- | ------------- |
| VolSync Backups | `10 9 * * *`  |
| VolSync Backups | `40 10 * * 6` |
| VolSync Backups | `40 9 * * 6`  |

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v0.14.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/job-ops)
- **App Sources:**
    - [github.com/DaKheera47/job-ops](https://github.com/DaKheera47/job-ops)
    - [github.com/DaKheera47/job-ops/pkgs/container/job-ops](https://github.com/DaKheera47/job-ops/pkgs/container/job-ops)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/pocket-id-client)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/volsync-target)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
