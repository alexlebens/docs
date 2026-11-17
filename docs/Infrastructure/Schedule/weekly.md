---
title: Weekly Jobs
description: Cron Jobs running each week
icon: material/calendar-today
---

<h1 align="center">Weekly Jobs</h1>

_Automated maintenance and backup tasks scheduled on specific days of the week._

=== "Sunday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | S3 Bucket Backups | `0 0 * * 0` |
    | 00:00 | [n8n-sandbox](../../Applications/cl01tl/n8n-sandbox.md) | N8n-sandbox Tasks | `0 0 * * 0` |
    | 00:00 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `0 0 * * 0` |
    | 00:00 | System | Other Tasks | `0 0 * * 0` |
    | 00:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 00:10 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `10 0 * * 0` |
    | 00:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 00:20 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `20 0 * * 0` |
    | 00:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 00:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 00:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 01:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:00 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `0 2 * * 0` |
    | 02:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:00 | System | Other Tasks | `0 2 * * 0` |
    | 02:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:10 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Backblaze B2) | `10 2 * * 0` |
    | 02:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:30 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `30 2 * * 0` |
    | 02:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:30 | System | Other Tasks | `30 2 * * 0` |
    | 02:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 02:40 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Raspberry Pi) | `40 2 * * 0` |
    | 02:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 03:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:00 | [foldergram](../../Applications/cl01tl/foldergram.md) | Foldergram Tasks | `0 4 * * 0` |
    | 04:00 | System | Other Tasks | `0 4 * * 0` |
    | 04:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 04:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 05:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 06:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:20 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:40 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 07:50 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 08:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 08:10 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `*/10 * * * *` |
    | 09:30 | [actual](../../Applications/cl01tl/actual.md) | VolSync Backups | `30 9 * * 0` |
    | 09:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 9 * * 0` |
    | 09:35 | System | Other Tasks | `35 9 * * 0` |
    | 09:40 | [grocy](../../Applications/cl01tl/grocy.md) | VolSync Backups | `40 9 * * 0` |
    | 09:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `45 9 * * 0` |
    | 09:45 | System | Other Tasks | `45 9 * * 0` |
    | 09:50 | [medialyze](../../Applications/cl01tl/medialyze.md) | VolSync Backups | `50 9 * * 0` |
    | 09:55 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `55 9 * * 0` |
    | 09:55 | System | Other Tasks | `55 9 * * 0` |
    | 10:00 | [radarr](../../Applications/cl01tl/radarr.md) | VolSync Backups | `0 10 * * 0` |
    | 10:00 | System | Other Tasks | `0 10 * * 0` |
    | 10:05 | [shelfmark](../../Applications/cl01tl/shelfmark.md) | VolSync Backups | `5 10 * * 0` |
    | 10:10 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `10 10 * * 0` |
    | 10:10 | System | Other Tasks | `10 10 * * 0` |
    | 10:30 | [actual](../../Applications/cl01tl/actual.md) | VolSync Backups | `30 10 * * 0` |
    | 10:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 10 * * 0` |
    | 10:35 | System | Other Tasks | `35 10 * * 0` |
    | 10:40 | [grocy](../../Applications/cl01tl/grocy.md) | VolSync Backups | `40 10 * * 0` |
    | 10:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `45 10 * * 0` |
    | 10:45 | System | Other Tasks | `45 10 * * 0` |
    | 10:50 | [medialyze](../../Applications/cl01tl/medialyze.md) | VolSync Backups | `50 10 * * 0` |
    | 10:55 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `55 10 * * 0` |
    | 10:55 | System | Other Tasks | `55 10 * * 0` |
    | 11:00 | [radarr](../../Applications/cl01tl/radarr.md) | VolSync Backups | `0 11 * * 0` |
    | 11:00 | System | Other Tasks | `0 11 * * 0` |
    | 11:05 | [shelfmark](../../Applications/cl01tl/shelfmark.md) | VolSync Backups | `5 11 * * 0` |
    | 11:10 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `10 11 * * 0` |
    | 11:10 | System | Other Tasks | `10 11 * * 0` |
    | 11:45 | [pricebuddy](../../Applications/cl01tl/pricebuddy.md) | VolSync Backups | `45 11 * * 0` |
    | 11:45 | System | Other Tasks | `45 11 * * 0` |
    | 12:45 | [pricebuddy](../../Applications/cl01tl/pricebuddy.md) | VolSync Backups | `45 12 * * 0` |
    | 12:45 | System | Other Tasks | `45 12 * * 0` |

=== "Monday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 02:00 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `0 2 * * 1` |
    | 02:05 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Backblaze B2) | `5 2 * * 1` |
    | 02:10 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Backups (Backblaze B2) | `10 2 * * 1` |
    | 02:30 | [cloudnative-pg](../../Applications/cl01tl/cloudnative-pg.md) | Postgres Backups | `30 2 * * 1` |
    | 02:35 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Raspberry Pi) | `35 2 * * 1` |
    | 02:40 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Bucket Backups | `40 2 * * 1` |
    | 02:40 | System | Other Tasks | `40 2 * * 1` |
    | 09:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 9 * * 1` |
    | 09:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 9 * * 1` |
    | 09:35 | System | Other Tasks | `35 9 * * 1` |
    | 09:40 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `40 9 * * 1` |
    | 09:45 | [lychee](../../Applications/cl01tl/lychee.md) | VolSync Backups | `45 9 * * 1` |
    | 09:45 | System | Other Tasks | `45 9 * * 1` |
    | 09:50 | [music-grabber](../../Applications/cl01tl/music-grabber.md) | VolSync Backups | `50 9 * * 1` |
    | 09:55 | [pipedash](../../Applications/cl01tl/pipedash.md) | VolSync Backups | `55 9 * * 1` |
    | 09:55 | System | Other Tasks | `55 9 * * 1` |
    | 10:00 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | VolSync Backups | `0 10 * * 1` |
    | 10:00 | System | Other Tasks | `0 10 * * 1` |
    | 10:05 | [sonarr](../../Applications/cl01tl/sonarr.md) | VolSync Backups | `5 10 * * 1` |
    | 10:05 | System | Other Tasks | `5 10 * * 1` |
    | 10:10 | [thingport](../../Applications/cl01tl/thingport.md) | VolSync Backups | `10 10 * * 1` |
    | 10:10 | System | Other Tasks | `10 10 * * 1` |
    | 10:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 10 * * 1` |
    | 10:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 10 * * 1` |
    | 10:35 | System | Other Tasks | `35 10 * * 1` |
    | 10:40 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `40 10 * * 1` |
    | 10:45 | [lychee](../../Applications/cl01tl/lychee.md) | VolSync Backups | `45 10 * * 1` |
    | 10:45 | System | Other Tasks | `45 10 * * 1` |
    | 10:50 | [music-grabber](../../Applications/cl01tl/music-grabber.md) | VolSync Backups | `50 10 * * 1` |
    | 10:55 | [pipedash](../../Applications/cl01tl/pipedash.md) | VolSync Backups | `55 10 * * 1` |
    | 10:55 | System | Other Tasks | `55 10 * * 1` |
    | 11:00 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | VolSync Backups | `0 11 * * 1` |
    | 11:00 | System | Other Tasks | `0 11 * * 1` |
    | 11:05 | [sonarr](../../Applications/cl01tl/sonarr.md) | VolSync Backups | `5 11 * * 1` |
    | 11:05 | System | Other Tasks | `5 11 * * 1` |
    | 11:10 | [thingport](../../Applications/cl01tl/thingport.md) | VolSync Backups | `10 11 * * 1` |
    | 11:10 | System | Other Tasks | `10 11 * * 1` |

=== "Tuesday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | Audiobookshelf Tasks | `0 0 1 * *` |
    | 02:00 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `0 2 * * 2` |
    | 02:00 | System | Other Tasks | `0 2 * * 2` |
    | 02:10 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Backblaze B2) | `10 2 * * 2` |
    | 02:30 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `30 2 * * 2` |
    | 02:30 | System | Other Tasks | `30 2 * * 2` |
    | 02:35 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Raspberry Pi) | `35 2 * * 2` |
    | 02:40 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Raspberry Pi) | `40 2 * * 2` |
    | 09:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 9 * * 2` |
    | 09:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 9 * * 2` |
    | 09:35 | System | Other Tasks | `35 9 * * 2` |
    | 09:40 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `40 9 * * 2` |
    | 09:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 9 * * 2` |
    | 09:45 | System | Other Tasks | `45 9 * * 2` |
    | 09:50 | [n8n](../../Applications/cl01tl/n8n.md) | VolSync Backups | `50 9 * * 2` |
    | 09:50 | System | Other Tasks | `50 9 * * 2` |
    | 09:55 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `55 9 * * 2` |
    | 09:55 | System | Other Tasks | `55 9 * * 2` |
    | 10:00 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | VolSync Backups | `0 10 * * 2` |
    | 10:00 | System | Other Tasks | `0 10 * * 2` |
    | 10:05 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | VolSync Backups | `5 10 * * 2` |
    | 10:05 | System | Other Tasks | `5 10 * * 2` |
    | 10:10 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `10 10 * * 2` |
    | 10:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 10 * * 2` |
    | 10:35 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `35 10 * * 2` |
    | 10:35 | System | Other Tasks | `35 10 * * 2` |
    | 10:40 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `40 10 * * 2` |
    | 10:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 10 * * 2` |
    | 10:45 | System | Other Tasks | `45 10 * * 2` |
    | 10:50 | [n8n](../../Applications/cl01tl/n8n.md) | VolSync Backups | `50 10 * * 2` |
    | 10:50 | System | Other Tasks | `50 10 * * 2` |
    | 10:55 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `55 10 * * 2` |
    | 10:55 | System | Other Tasks | `55 10 * * 2` |
    | 11:00 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | VolSync Backups | `0 11 * * 2` |
    | 11:00 | System | Other Tasks | `0 11 * * 2` |
    | 11:05 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | VolSync Backups | `5 11 * * 2` |
    | 11:05 | System | Other Tasks | `5 11 * * 2` |
    | 11:10 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `10 11 * * 2` |

=== "Wednesday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 02:00 | [homebox](../../Applications/cl01tl/homebox.md) | S3 Bucket Backups | `0 2 * * 3` |
    | 02:00 | System | Other Tasks | `0 2 * * 3` |
    | 02:05 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Backblaze B2) | `5 2 * * 3` |
    | 02:30 | [homebox](../../Applications/cl01tl/homebox.md) | S3 Bucket Backups | `30 2 * * 3` |
    | 02:30 | System | Other Tasks | `30 2 * * 3` |
    | 02:35 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Raspberry Pi) | `35 2 * * 3` |
    | 09:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 9 * * 3` |
    | 09:35 | [foldergram](../../Applications/cl01tl/foldergram.md) | VolSync Backups | `35 9 * * 3` |
    | 09:35 | System | Other Tasks | `35 9 * * 3` |
    | 09:40 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `40 9 * * 3` |
    | 09:40 | System | Other Tasks | `40 9 * * 3` |
    | 09:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 9 * * 3` |
    | 09:45 | System | Other Tasks | `45 9 * * 3` |
    | 09:50 | [navidrome](../../Applications/cl01tl/navidrome.md) | VolSync Backups | `50 9 * * 3` |
    | 09:50 | System | Other Tasks | `50 9 * * 3` |
    | 09:55 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `55 9 * * 3` |
    | 09:55 | System | Other Tasks | `55 9 * * 3` |
    | 10:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | VolSync Backups | `0 10 * * 3` |
    | 10:00 | System | Other Tasks | `0 10 * * 3` |
    | 10:05 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | VolSync Backups | `5 10 * * 3` |
    | 10:05 | System | Other Tasks | `5 10 * * 3` |
    | 10:10 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `10 10 * * 3` |
    | 10:30 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `30 10 * * 3` |
    | 10:35 | [foldergram](../../Applications/cl01tl/foldergram.md) | VolSync Backups | `35 10 * * 3` |
    | 10:35 | System | Other Tasks | `35 10 * * 3` |
    | 10:40 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `40 10 * * 3` |
    | 10:40 | System | Other Tasks | `40 10 * * 3` |
    | 10:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 10 * * 3` |
    | 10:45 | System | Other Tasks | `45 10 * * 3` |
    | 10:50 | [navidrome](../../Applications/cl01tl/navidrome.md) | VolSync Backups | `50 10 * * 3` |
    | 10:50 | System | Other Tasks | `50 10 * * 3` |
    | 10:55 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `55 10 * * 3` |
    | 10:55 | System | Other Tasks | `55 10 * * 3` |
    | 11:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | VolSync Backups | `0 11 * * 3` |
    | 11:00 | System | Other Tasks | `0 11 * * 3` |
    | 11:05 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | VolSync Backups | `5 11 * * 3` |
    | 11:05 | System | Other Tasks | `5 11 * * 3` |
    | 11:10 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `10 11 * * 3` |

=== "Thursday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 02:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Backblaze B2) | `0 2 * * 4` |
    | 02:05 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Backblaze B2) | `5 2 * * 4` |
    | 02:30 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Raspberry Pi) | `30 2 * * 4` |
    | 02:35 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Raspberry Pi) | `35 2 * * 4` |
    | 09:30 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `30 9 * * 4` |
    | 09:35 | [freshrss](../../Applications/cl01tl/freshrss.md) | VolSync Backups | `35 9 * * 4` |
    | 09:35 | [job-ops](../../Applications/cl01tl/job-ops.md) | VolSync Backups | `35 9 * * 4` |
    | 09:35 | System | Other Tasks | `35 9 * * 4` |
    | 09:40 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `40 9 * * 4` |
    | 09:40 | System | Other Tasks | `40 9 * * 4` |
    | 09:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 9 * * 4` |
    | 09:45 | System | Other Tasks | `45 9 * * 4` |
    | 09:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 9 * * 4` |
    | 09:50 | System | Other Tasks | `50 9 * * 4` |
    | 09:55 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `55 9 * * 4` |
    | 09:55 | System | Other Tasks | `55 9 * * 4` |
    | 10:00 | [rybbit](../../Applications/cl01tl/rybbit.md) | VolSync Backups | `0 10 * * 4` |
    | 10:00 | System | Other Tasks | `0 10 * * 4` |
    | 10:05 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | VolSync Backups | `5 10 * * 4` |
    | 10:05 | System | Other Tasks | `5 10 * * 4` |
    | 10:10 | System | Other Tasks | `10 10 * * 4` |
    | 10:10 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `10 10 * * 4` |
    | 10:30 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `30 10 * * 4` |
    | 10:35 | [freshrss](../../Applications/cl01tl/freshrss.md) | VolSync Backups | `35 10 * * 4` |
    | 10:35 | [job-ops](../../Applications/cl01tl/job-ops.md) | VolSync Backups | `35 10 * * 4` |
    | 10:35 | System | Other Tasks | `35 10 * * 4` |
    | 10:40 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `40 10 * * 4` |
    | 10:40 | System | Other Tasks | `40 10 * * 4` |
    | 10:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 10 * * 4` |
    | 10:45 | System | Other Tasks | `45 10 * * 4` |
    | 10:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 10 * * 4` |
    | 10:50 | System | Other Tasks | `50 10 * * 4` |
    | 10:55 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `55 10 * * 4` |
    | 10:55 | System | Other Tasks | `55 10 * * 4` |
    | 11:00 | [rybbit](../../Applications/cl01tl/rybbit.md) | VolSync Backups | `0 11 * * 4` |
    | 11:00 | System | Other Tasks | `0 11 * * 4` |
    | 11:05 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | VolSync Backups | `5 11 * * 4` |
    | 11:05 | System | Other Tasks | `5 11 * * 4` |
    | 11:10 | System | Other Tasks | `10 11 * * 4` |
    | 11:10 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `10 11 * * 4` |

=== "Friday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 02:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Backblaze B2) | `0 2 * * 5` |
    | 02:05 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `5 2 * * 5` |
    | 02:05 | System | Other Tasks | `5 2 * * 5` |
    | 02:30 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Raspberry Pi) | `30 2 * * 5` |
    | 02:35 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `35 2 * * 5` |
    | 02:35 | System | Other Tasks | `35 2 * * 5` |
    | 09:30 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `30 9 * * 5` |
    | 09:35 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `35 9 * * 5` |
    | 09:40 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `40 9 * * 5` |
    | 09:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 9 * * 5` |
    | 09:45 | System | Other Tasks | `45 9 * * 5` |
    | 09:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 9 * * 5` |
    | 09:50 | System | Other Tasks | `50 9 * * 5` |
    | 09:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 9 * * 5` |
    | 09:55 | System | Other Tasks | `55 9 * * 5` |
    | 10:00 | [searxng](../../Applications/cl01tl/searxng.md) | VolSync Backups | `0 10 * * 5` |
    | 10:05 | [subwave](../../Applications/cl01tl/subwave.md) | VolSync Backups | `5 10 * * 5` |
    | 10:30 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `30 10 * * 5` |
    | 10:35 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `35 10 * * 5` |
    | 10:40 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `40 10 * * 5` |
    | 10:45 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `45 10 * * 5` |
    | 10:45 | System | Other Tasks | `45 10 * * 5` |
    | 10:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 10 * * 5` |
    | 10:50 | System | Other Tasks | `50 10 * * 5` |
    | 10:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 10 * * 5` |
    | 10:55 | System | Other Tasks | `55 10 * * 5` |
    | 11:00 | [searxng](../../Applications/cl01tl/searxng.md) | VolSync Backups | `0 11 * * 5` |
    | 11:05 | [subwave](../../Applications/cl01tl/subwave.md) | VolSync Backups | `5 11 * * 5` |

=== "Saturday"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 02:05 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Backblaze B2) | `5 2 * * 6` |
    | 02:30 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Raspberry Pi) | `30 2 * * 6` |
    | 02:35 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Raspberry Pi) | `35 2 * * 6` |
    | 09:30 | [bazarr](../../Applications/cl01tl/bazarr.md) | VolSync Backups | `30 9 * * 6` |
    | 09:35 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `35 9 * * 6` |
    | 09:40 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `40 9 * * 6` |
    | 09:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 9 * * 6` |
    | 09:50 | System | Other Tasks | `50 9 * * 6` |
    | 09:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 9 * * 6` |
    | 09:55 | System | Other Tasks | `55 9 * * 6` |
    | 10:00 | [seerr](../../Applications/cl01tl/seerr.md) | VolSync Backups | `0 10 * * 6` |
    | 10:05 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `5 10 * * 6` |
    | 10:05 | System | Other Tasks | `5 10 * * 6` |
    | 10:30 | [bazarr](../../Applications/cl01tl/bazarr.md) | VolSync Backups | `30 10 * * 6` |
    | 10:35 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `35 10 * * 6` |
    | 10:40 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `40 10 * * 6` |
    | 10:45 | [mealie](../../Applications/cl01tl/mealie.md) | VolSync Backups | `45 10 * * 6` |
    | 10:45 | System | Other Tasks | `45 10 * * 6` |
    | 10:50 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `50 10 * * 6` |
    | 10:50 | System | Other Tasks | `50 10 * * 6` |
    | 10:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 10 * * 6` |
    | 10:55 | System | Other Tasks | `55 10 * * 6` |
    | 11:00 | [seerr](../../Applications/cl01tl/seerr.md) | VolSync Backups | `0 11 * * 6` |
    | 11:05 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `5 11 * * 6` |
    | 11:05 | System | Other Tasks | `5 11 * * 6` |
