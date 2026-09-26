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

Blocks and mutes YouTube ads.

Connected to living room TV.

## Deployed Resources

| Component              | Details                  |
| ---------------------- | ------------------------ |
| **Compute (Requests)** | `1m` CPU / `50Mi` Memory |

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
