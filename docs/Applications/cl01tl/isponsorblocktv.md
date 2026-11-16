---
title: Isponsorblocktv
description: >-
    A jailbreak tweak that implements the sponsorblock api to skip sponsorships in youtube videos.
icon: simple/adblock
---

<h1 align="center">iSponsorBlockTV</h1>

<figure markdown="span">
  ![iSponsorBlockTV](/images/logos/kubernetes.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A jailbreak tweak that implements the sponsorblock api to skip sponsorships in youtube videos.</figcaption>
</figure>

</br>

## Notes

iSponsorBlockTV automatically detects, skips, or mutes sponsored segments, intros, outros, and subscribe reminders in YouTube videos playing on connected smart TVs using the crowd-sourced SponsorBlock database.

Blocks and mutes YouTube ads and sponsored segments on living room television clients without requiring rooted/jailbroken devices.

Connected to living room TV.

### Key Features

- **Automated Segment Skipping:** Continuously monitors active YouTube playback sessions on target smart TVs, automatically seeking past sponsorships, self-promotions, and recaps.
- **Configurable Action Categories:** Supports custom actions per segment type (e.g., skip sponsorship, mute music intros, skip filler).
- **Stateless & Hardened Runtime:** Deployed with non-root security context (`runAsUser: 65534`, `nobody`), read-only root filesystem, dropped capabilities (`drop: [ALL]`), and an emptyDir scratch `/tmp` volume.
- **Secret-Managed Configuration:** TV device tokens, IP bindings, and API options mounted read-only from a Kubernetes Secret (`isponsorblocktv-config`).

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `1m` CPU / `60Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v2.11.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/isponsorblocktv)
- **App Sources:**
    - [github.com/dmunozv04/iSponsorBlockTV](https://github.com/dmunozv04/iSponsorBlockTV)
    - [github.com/dmunozv04/iSponsorBlockTV/pkgs/container/isponsorblocktv](https://github.com/dmunozv04/iSponsorBlockTV/pkgs/container/isponsorblocktv)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
