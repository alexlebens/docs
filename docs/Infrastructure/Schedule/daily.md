---
title: Daily Jobs
description: Cron Jobs running each day
icon: material/calendar-today
---

<h1 align="center">Daily Jobs</h1>

_Summary of all automated tasks and backups scheduled to run daily across the cluster._

=== "Time Window"

    ### Overnight (00:00 – 06:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | Postgres Backups | `0 0 0 * * *` |
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | VolSync Backups | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/cl01tl/komodo.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | System | Other Tasks | `0 0 * * *` |
    | 00:00 | System | Other Tasks | `0 */6 * * *` |
    | 00:00 | System | Postgres Backups | `0 0 0 * * *` |
    | 00:00 | System | S3 Bucket Backups | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `0 2 * * *` |
    | 02:00 | System | Other Tasks | `0 2 * * *` |
    | 03:00 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [stack](../../Applications/cl01tl/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | System | Other Tasks | `0 3 * * *` |
    | 03:05 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `5 3 * * *` |
    | 03:05 | System | Other Tasks | `5 3 * * *` |
    | 03:10 | [homebox](../../Applications/cl01tl/homebox.md) | S3 Bucket Backups | `10 3 * * *` |
    | 03:10 | System | Other Tasks | `10 3 * * *` |
    | 03:15 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Synology NAS) | `15 3 * * *` |
    | 03:20 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Synology NAS) | `20 3 * * *` |
    | 03:25 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Synology NAS) | `25 3 * * *` |
    | 03:35 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Synology NAS) | `35 3 * * *` |
    | 03:40 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Synology NAS) | `40 3 * * *` |
    | 03:45 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `45 3 * * *` |
    | 03:45 | System | Other Tasks | `45 3 * * *` |
    | 03:50 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Synology NAS) | `50 3 * * *` |
    | 03:55 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Bucket Backups | `55 3 * * *` |
    | 03:55 | System | Other Tasks | `55 3 * * *` |
    | 04:00 | [openbao](../../Applications/cl01tl/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 4 * * *` |
    | 04:00 | System | Other Tasks | `0 4 * * *` |
    | 04:00 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Synology NAS) | `0 4 * * *` |
    | 05:00 | [affine](../../Applications/cl01tl/affine.md) | Postgres Backups | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | Postgres Backups | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/cl01tl/donetick.md) | Postgres Backups | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/cl01tl/freshrss.md) | Postgres Backups | `0 15 5 * * *` |
    | 05:20 | [grafana-operator](../../Applications/cl01tl/grafana-operator.md) | Postgres Backups | `0 20 5 * * *` |
    | 05:25 | [harbor](../../Applications/cl01tl/harbor.md) | Postgres Backups | `0 25 5 * * *` |
    | 05:30 | [homebox](../../Applications/cl01tl/homebox.md) | Postgres Backups | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/cl01tl/immich.md) | Postgres Backups | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/cl01tl/kaneo.md) | Postgres Backups | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | Postgres Backups | `0 45 5 * * *` |
    | 05:50 | [lychee](../../Applications/cl01tl/lychee.md) | Postgres Backups | `0 50 5 * * *` |
    | 05:55 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | Postgres Backups | `0 55 5 * * *` |
    | 06:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 06:00 | [mealie](../../Applications/cl01tl/mealie.md) | Postgres Backups | `0 0 6 * * *` |
    | 06:00 | System | Other Tasks | `0 */6 * * *` |
    | 06:05 | [n8n](../../Applications/cl01tl/n8n.md) | Postgres Backups | `0 5 6 * * *` |
    | 06:10 | [n8n](../../Applications/cl01tl/n8n.md) | Postgres Backups | `0 10 6 * * *` |
    | 06:15 | [navidrome](../../Applications/cl01tl/navidrome.md) | Postgres Backups | `0 15 6 * * *` |
    | 06:20 | [ntfy](../../Applications/cl01tl/ntfy.md) | Postgres Backups | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | Postgres Backups | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | Postgres Backups | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | Postgres Backups | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/cl01tl/postiz.md) | Postgres Backups | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/cl01tl/radarr.md) | Postgres Backups | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | Postgres Backups | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | Postgres Backups | `0 55 6 * * *` |

    ### Morning Backups (07:00 – 11:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | Postgres Backups | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | Postgres Backups | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/cl01tl/rybbit.md) | Postgres Backups | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/cl01tl/sonarr.md) | Postgres Backups | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | Postgres Backups | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | Postgres Backups | `0 25 7 * * *` |
    | 07:30 | [actual](../../Applications/cl01tl/actual.md) | VolSync Backups | `30 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | Postgres Backups | `0 30 7 * * *` |
    | 07:35 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `35 7 * * *` |
    | 07:35 | [streamystats](../../Applications/cl01tl/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | [thingport](../../Applications/cl01tl/thingport.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | System | Postgres Backups | `0 35 7 * * *` |
    | 07:40 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `40 7 * * *` |
    | 07:40 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | Postgres Backups | `0 40 7 * * *` |
    | 07:45 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `45 7 * * *` |
    | 07:45 | [pipedash](../../Applications/cl01tl/pipedash.md) | Postgres Backups | `0 45 7 * * *` |
    | 07:45 | System | Postgres Backups | `0 45 7 * * *` |
    | 07:45 | [yamtrack](../../Applications/cl01tl/yamtrack.md) | Postgres Backups | `0 45 7 * * *` |
    | 07:50 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `50 7 * * *` |
    | 07:55 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `55 7 * * *` |
    | 08:00 | [bazarr](../../Applications/cl01tl/bazarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | System | Other Tasks | `5 8 * * *` |
    | 08:10 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | System | Other Tasks | `10 8 * * *` |
    | 08:15 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | System | Other Tasks | `15 8 * * *` |
    | 08:20 | [foldergram](../../Applications/cl01tl/foldergram.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | System | Other Tasks | `20 8 * * *` |
    | 08:25 | [freshrss](../../Applications/cl01tl/freshrss.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [job-ops](../../Applications/cl01tl/job-ops.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | System | Other Tasks | `25 8 * * *` |
    | 08:30 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grocy](../../Applications/cl01tl/grocy.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `55 8 * * *` |
    | 08:55 | System | Other Tasks | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:00 | System | Other Tasks | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `15 9 * * *` |
    | 09:15 | System | Other Tasks | `15 9 * * *` |
    | 09:20 | [lychee](../../Applications/cl01tl/lychee.md) | VolSync Backups | `20 9 * * *` |
    | 09:20 | System | Other Tasks | `20 9 * * *` |
    | 09:25 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `25 9 * * *` |
    | 09:25 | System | Other Tasks | `25 9 * * *` |
    | 09:30 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `30 9 * * *` |
    | 09:30 | System | Other Tasks | `30 9 * * *` |
    | 09:35 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `35 9 * * *` |
    | 09:35 | System | Other Tasks | `35 9 * * *` |
    | 09:40 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `40 9 * * *` |
    | 09:40 | System | Other Tasks | `40 9 * * *` |
    | 09:45 | [mealie](../../Applications/cl01tl/mealie.md) | VolSync Backups | `45 9 * * *` |
    | 09:45 | System | Other Tasks | `45 9 * * *` |
    | 09:50 | [medialyze](../../Applications/cl01tl/medialyze.md) | VolSync Backups | `50 9 * * *` |
    | 09:55 | [music-grabber](../../Applications/cl01tl/music-grabber.md) | VolSync Backups | `55 9 * * *` |
    | 10:00 | [n8n](../../Applications/cl01tl/n8n.md) | VolSync Backups | `0 10 * * *` |
    | 10:00 | System | Other Tasks | `0 10 * * *` |
    | 10:05 | [navidrome](../../Applications/cl01tl/navidrome.md) | VolSync Backups | `5 10 * * *` |
    | 10:05 | System | Other Tasks | `5 10 * * *` |
    | 10:10 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `10 10 * * *` |
    | 10:10 | System | Other Tasks | `10 10 * * *` |
    | 10:15 | [memos](../../Applications/cl01tl/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 10:15 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `15 10 * * *` |
    | 10:15 | System | Other Tasks | `15 10 * * *` |
    | 10:15 | System | Postgres Backups | `0 15 10 * * *` |
    | 10:20 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `20 10 * * *` |
    | 10:20 | System | Other Tasks | `20 10 * * *` |
    | 10:25 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `25 10 * * *` |
    | 10:25 | System | Other Tasks | `25 10 * * *` |
    | 10:30 | [pipedash](../../Applications/cl01tl/pipedash.md) | VolSync Backups | `30 10 * * *` |
    | 10:30 | System | Other Tasks | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:35 | System | Other Tasks | `35 10 * * *` |
    | 10:40 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `40 10 * * *` |
    | 10:40 | System | Other Tasks | `40 10 * * *` |
    | 10:45 | [pricebuddy](../../Applications/cl01tl/pricebuddy.md) | VolSync Backups | `45 10 * * *` |
    | 10:45 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `45 10 * * *` |
    | 10:45 | System | Other Tasks | `45 10 * * *` |
    | 10:50 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `50 10 * * *` |
    | 10:50 | System | Other Tasks | `50 10 * * *` |
    | 10:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 10 * * *` |
    | 10:55 | System | Other Tasks | `55 10 * * *` |
    | 11:00 | [radarr](../../Applications/cl01tl/radarr.md) | VolSync Backups | `0 11 * * *` |
    | 11:00 | System | Other Tasks | `0 11 * * *` |
    | 11:05 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | VolSync Backups | `5 11 * * *` |
    | 11:05 | System | Other Tasks | `5 11 * * *` |
    | 11:10 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | VolSync Backups | `10 11 * * *` |
    | 11:10 | System | Other Tasks | `10 11 * * *` |
    | 11:15 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | VolSync Backups | `15 11 * * *` |
    | 11:15 | System | Other Tasks | `15 11 * * *` |
    | 11:20 | [rybbit](../../Applications/cl01tl/rybbit.md) | VolSync Backups | `20 11 * * *` |
    | 11:20 | System | Other Tasks | `20 11 * * *` |
    | 11:25 | [searxng](../../Applications/cl01tl/searxng.md) | VolSync Backups | `25 11 * * *` |
    | 11:30 | [seerr](../../Applications/cl01tl/seerr.md) | VolSync Backups | `30 11 * * *` |
    | 11:35 | [shelfmark](../../Applications/cl01tl/shelfmark.md) | VolSync Backups | `35 11 * * *` |
    | 11:40 | [sonarr](../../Applications/cl01tl/sonarr.md) | VolSync Backups | `40 11 * * *` |
    | 11:40 | System | Other Tasks | `40 11 * * *` |
    | 11:45 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | VolSync Backups | `45 11 * * *` |
    | 11:45 | System | Other Tasks | `45 11 * * *` |
    | 11:50 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | VolSync Backups | `50 11 * * *` |
    | 11:50 | System | Other Tasks | `50 11 * * *` |
    | 11:55 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | VolSync Backups | `55 11 * * *` |
    | 11:55 | System | Other Tasks | `55 11 * * *` |

    ### Afternoon & Evening (12:00 – 23:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 12:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 12:00 | [subwave](../../Applications/cl01tl/subwave.md) | VolSync Backups | `0 12 * * *` |
    | 12:00 | System | Other Tasks | `0 */6 * * *` |
    | 12:05 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `5 12 * * *` |
    | 12:05 | System | Other Tasks | `5 12 * * *` |
    | 12:10 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `10 12 * * *` |
    | 12:10 | System | Other Tasks | `10 12 * * *` |
    | 12:15 | [thingport](../../Applications/cl01tl/thingport.md) | VolSync Backups | `15 12 * * *` |
    | 12:15 | System | Other Tasks | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | System | Other Tasks | `30 12 * * *` |
    | 12:30 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `30 12 * * *` |
    | 15:10 | [outline](../../Applications/cl01tl/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:10 | System | Postgres Backups | `0 10 15 * * *` |
    | 15:25 | [blocky](../../Applications/cl01tl/blocky.md) | Postgres Backups | `0 25 15 * * *` |
    | 18:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 18:00 | System | Other Tasks | `0 */6 * * *` |

=== "VolSync Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | VolSync Backups | `0 0 * * *` |
    | 07:30 | [actual](../../Applications/cl01tl/actual.md) | VolSync Backups | `30 7 * * *` |
    | 07:35 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `35 7 * * *` |
    | 07:40 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `40 7 * * *` |
    | 07:45 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `45 7 * * *` |
    | 07:50 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `50 7 * * *` |
    | 07:55 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `55 7 * * *` |
    | 08:00 | [bazarr](../../Applications/cl01tl/bazarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [foldergram](../../Applications/cl01tl/foldergram.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [freshrss](../../Applications/cl01tl/freshrss.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [job-ops](../../Applications/cl01tl/job-ops.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grocy](../../Applications/cl01tl/grocy.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `15 9 * * *` |
    | 09:20 | [lychee](../../Applications/cl01tl/lychee.md) | VolSync Backups | `20 9 * * *` |
    | 09:25 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `25 9 * * *` |
    | 09:30 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `30 9 * * *` |
    | 09:35 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `35 9 * * *` |
    | 09:40 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | VolSync Backups | `40 9 * * *` |
    | 09:45 | [mealie](../../Applications/cl01tl/mealie.md) | VolSync Backups | `45 9 * * *` |
    | 09:50 | [medialyze](../../Applications/cl01tl/medialyze.md) | VolSync Backups | `50 9 * * *` |
    | 09:55 | [music-grabber](../../Applications/cl01tl/music-grabber.md) | VolSync Backups | `55 9 * * *` |
    | 10:00 | [n8n](../../Applications/cl01tl/n8n.md) | VolSync Backups | `0 10 * * *` |
    | 10:05 | [navidrome](../../Applications/cl01tl/navidrome.md) | VolSync Backups | `5 10 * * *` |
    | 10:10 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `10 10 * * *` |
    | 10:15 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `15 10 * * *` |
    | 10:20 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `20 10 * * *` |
    | 10:25 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `25 10 * * *` |
    | 10:30 | [pipedash](../../Applications/cl01tl/pipedash.md) | VolSync Backups | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:40 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `40 10 * * *` |
    | 10:45 | [pricebuddy](../../Applications/cl01tl/pricebuddy.md) | VolSync Backups | `45 10 * * *` |
    | 10:45 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `45 10 * * *` |
    | 10:50 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `50 10 * * *` |
    | 10:55 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `55 10 * * *` |
    | 11:00 | [radarr](../../Applications/cl01tl/radarr.md) | VolSync Backups | `0 11 * * *` |
    | 11:05 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | VolSync Backups | `5 11 * * *` |
    | 11:10 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | VolSync Backups | `10 11 * * *` |
    | 11:15 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | VolSync Backups | `15 11 * * *` |
    | 11:20 | [rybbit](../../Applications/cl01tl/rybbit.md) | VolSync Backups | `20 11 * * *` |
    | 11:25 | [searxng](../../Applications/cl01tl/searxng.md) | VolSync Backups | `25 11 * * *` |
    | 11:30 | [seerr](../../Applications/cl01tl/seerr.md) | VolSync Backups | `30 11 * * *` |
    | 11:35 | [shelfmark](../../Applications/cl01tl/shelfmark.md) | VolSync Backups | `35 11 * * *` |
    | 11:40 | [sonarr](../../Applications/cl01tl/sonarr.md) | VolSync Backups | `40 11 * * *` |
    | 11:45 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | VolSync Backups | `45 11 * * *` |
    | 11:50 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | VolSync Backups | `50 11 * * *` |
    | 11:55 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | VolSync Backups | `55 11 * * *` |
    | 12:00 | [subwave](../../Applications/cl01tl/subwave.md) | VolSync Backups | `0 12 * * *` |
    | 12:05 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `5 12 * * *` |
    | 12:10 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `10 12 * * *` |
    | 12:15 | [thingport](../../Applications/cl01tl/thingport.md) | VolSync Backups | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `30 12 * * *` |

=== "Postgres Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | Postgres Backups | `0 0 0 * * *` |
    | 00:00 | System | Postgres Backups | `0 0 0 * * *` |
    | 05:00 | [affine](../../Applications/cl01tl/affine.md) | Postgres Backups | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | Postgres Backups | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/cl01tl/donetick.md) | Postgres Backups | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/cl01tl/freshrss.md) | Postgres Backups | `0 15 5 * * *` |
    | 05:20 | [grafana-operator](../../Applications/cl01tl/grafana-operator.md) | Postgres Backups | `0 20 5 * * *` |
    | 05:25 | [harbor](../../Applications/cl01tl/harbor.md) | Postgres Backups | `0 25 5 * * *` |
    | 05:30 | [homebox](../../Applications/cl01tl/homebox.md) | Postgres Backups | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/cl01tl/immich.md) | Postgres Backups | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/cl01tl/kaneo.md) | Postgres Backups | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | Postgres Backups | `0 45 5 * * *` |
    | 05:50 | [lychee](../../Applications/cl01tl/lychee.md) | Postgres Backups | `0 50 5 * * *` |
    | 05:55 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | Postgres Backups | `0 55 5 * * *` |
    | 06:00 | [mealie](../../Applications/cl01tl/mealie.md) | Postgres Backups | `0 0 6 * * *` |
    | 06:05 | [n8n](../../Applications/cl01tl/n8n.md) | Postgres Backups | `0 5 6 * * *` |
    | 06:10 | [n8n](../../Applications/cl01tl/n8n.md) | Postgres Backups | `0 10 6 * * *` |
    | 06:15 | [navidrome](../../Applications/cl01tl/navidrome.md) | Postgres Backups | `0 15 6 * * *` |
    | 06:20 | [ntfy](../../Applications/cl01tl/ntfy.md) | Postgres Backups | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | Postgres Backups | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | Postgres Backups | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | Postgres Backups | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/cl01tl/postiz.md) | Postgres Backups | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/cl01tl/radarr.md) | Postgres Backups | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | Postgres Backups | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | Postgres Backups | `0 55 6 * * *` |
    | 07:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | Postgres Backups | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | Postgres Backups | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/cl01tl/rybbit.md) | Postgres Backups | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/cl01tl/sonarr.md) | Postgres Backups | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | Postgres Backups | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | Postgres Backups | `0 25 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | Postgres Backups | `0 30 7 * * *` |
    | 07:35 | [streamystats](../../Applications/cl01tl/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | [thingport](../../Applications/cl01tl/thingport.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | System | Postgres Backups | `0 35 7 * * *` |
    | 07:40 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | Postgres Backups | `0 40 7 * * *` |
    | 07:45 | [pipedash](../../Applications/cl01tl/pipedash.md) | Postgres Backups | `0 45 7 * * *` |
    | 07:45 | System | Postgres Backups | `0 45 7 * * *` |
    | 07:45 | [yamtrack](../../Applications/cl01tl/yamtrack.md) | Postgres Backups | `0 45 7 * * *` |
    | 10:15 | [memos](../../Applications/cl01tl/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 10:15 | System | Postgres Backups | `0 15 10 * * *` |
    | 15:10 | [outline](../../Applications/cl01tl/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:10 | System | Postgres Backups | `0 10 15 * * *` |
    | 15:25 | [blocky](../../Applications/cl01tl/blocky.md) | Postgres Backups | `0 25 15 * * *` |

=== "System & App Tasks"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 00:00 | [gitea](../../Applications/cl01tl/gitea.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/cl01tl/komodo.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | System | Other Tasks | `0 0 * * *` |
    | 00:00 | System | Other Tasks | `0 */6 * * *` |
    | 00:00 | System | S3 Bucket Backups | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `0 2 * * *` |
    | 02:00 | System | Other Tasks | `0 2 * * *` |
    | 03:00 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [stack](../../Applications/cl01tl/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | System | Other Tasks | `0 3 * * *` |
    | 03:05 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `5 3 * * *` |
    | 03:05 | System | Other Tasks | `5 3 * * *` |
    | 03:10 | [homebox](../../Applications/cl01tl/homebox.md) | S3 Bucket Backups | `10 3 * * *` |
    | 03:10 | System | Other Tasks | `10 3 * * *` |
    | 03:15 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Synology NAS) | `15 3 * * *` |
    | 03:20 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Synology NAS) | `20 3 * * *` |
    | 03:25 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Synology NAS) | `25 3 * * *` |
    | 03:35 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Synology NAS) | `35 3 * * *` |
    | 03:40 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Synology NAS) | `40 3 * * *` |
    | 03:45 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `45 3 * * *` |
    | 03:45 | System | Other Tasks | `45 3 * * *` |
    | 03:50 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Synology NAS) | `50 3 * * *` |
    | 03:55 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Bucket Backups | `55 3 * * *` |
    | 03:55 | System | Other Tasks | `55 3 * * *` |
    | 04:00 | [openbao](../../Applications/cl01tl/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 4 * * *` |
    | 04:00 | System | Other Tasks | `0 4 * * *` |
    | 04:00 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Synology NAS) | `0 4 * * *` |
    | 06:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 06:00 | System | Other Tasks | `0 */6 * * *` |
    | 08:05 | System | Other Tasks | `5 8 * * *` |
    | 08:10 | System | Other Tasks | `10 8 * * *` |
    | 08:15 | System | Other Tasks | `15 8 * * *` |
    | 08:20 | System | Other Tasks | `20 8 * * *` |
    | 08:25 | System | Other Tasks | `25 8 * * *` |
    | 08:55 | System | Other Tasks | `55 8 * * *` |
    | 09:00 | System | Other Tasks | `0 9 * * *` |
    | 09:15 | System | Other Tasks | `15 9 * * *` |
    | 09:20 | System | Other Tasks | `20 9 * * *` |
    | 09:25 | System | Other Tasks | `25 9 * * *` |
    | 09:30 | System | Other Tasks | `30 9 * * *` |
    | 09:35 | System | Other Tasks | `35 9 * * *` |
    | 09:40 | System | Other Tasks | `40 9 * * *` |
    | 09:45 | System | Other Tasks | `45 9 * * *` |
    | 10:00 | System | Other Tasks | `0 10 * * *` |
    | 10:05 | System | Other Tasks | `5 10 * * *` |
    | 10:10 | System | Other Tasks | `10 10 * * *` |
    | 10:15 | System | Other Tasks | `15 10 * * *` |
    | 10:20 | System | Other Tasks | `20 10 * * *` |
    | 10:25 | System | Other Tasks | `25 10 * * *` |
    | 10:30 | System | Other Tasks | `30 10 * * *` |
    | 10:35 | System | Other Tasks | `35 10 * * *` |
    | 10:40 | System | Other Tasks | `40 10 * * *` |
    | 10:45 | System | Other Tasks | `45 10 * * *` |
    | 10:50 | System | Other Tasks | `50 10 * * *` |
    | 10:55 | System | Other Tasks | `55 10 * * *` |
    | 11:00 | System | Other Tasks | `0 11 * * *` |
    | 11:05 | System | Other Tasks | `5 11 * * *` |
    | 11:10 | System | Other Tasks | `10 11 * * *` |
    | 11:15 | System | Other Tasks | `15 11 * * *` |
    | 11:20 | System | Other Tasks | `20 11 * * *` |
    | 11:40 | System | Other Tasks | `40 11 * * *` |
    | 11:45 | System | Other Tasks | `45 11 * * *` |
    | 11:50 | System | Other Tasks | `50 11 * * *` |
    | 11:55 | System | Other Tasks | `55 11 * * *` |
    | 12:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 12:00 | System | Other Tasks | `0 */6 * * *` |
    | 12:05 | System | Other Tasks | `5 12 * * *` |
    | 12:10 | System | Other Tasks | `10 12 * * *` |
    | 12:15 | System | Other Tasks | `15 12 * * *` |
    | 12:30 | System | Other Tasks | `30 12 * * *` |
    | 18:00 | [gitea](../../Applications/cl01tl/gitea.md) | Gitea Tasks | `0 */6 * * *` |
    | 18:00 | System | Other Tasks | `0 */6 * * *` |
