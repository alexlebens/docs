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
    | 00:00 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [gitea](../../Applications/ps10rp/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/cl01tl/komodo.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Bucket Backups | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [garage](../../Applications/ps02sn/garage.md) | Garage Metadata Snapshots | `0 3 * * *` |
    | 03:00 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [stack](../../Applications/cl01tl/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:05 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Synology NAS) | `5 3 * * *` |
    | 04:00 | [openbao](../../Applications/cl01tl/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 4 * * *` |
    | 05:00 | [affine](../../Applications/cl01tl/affine.md) | Affine Tasks | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | Dawarich Tasks | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/cl01tl/donetick.md) | Donetick Tasks | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/cl01tl/freshrss.md) | Freshrss Tasks | `0 15 5 * * *` |
    | 05:20 | [gitea](../../Applications/ps10rp/gitea.md) | Gitea Tasks | `0 20 5 * * *` |
    | 05:25 | [grafana-operator](../../Applications/cl01tl/grafana-operator.md) | Grafana-operator Tasks | `0 25 5 * * *` |
    | 05:30 | [harbor](../../Applications/cl01tl/harbor.md) | Harbor Tasks | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/cl01tl/immich.md) | Immich Tasks | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/cl01tl/kaneo.md) | Kaneo Tasks | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | Lidarr Tasks | `0 45 5 * * *` |
    | 05:50 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | Matrix-synapse Tasks | `0 50 5 * * *` |
    | 05:55 | [mealie](../../Applications/cl01tl/mealie.md) | Mealie Tasks | `0 55 5 * * *` |
    | 06:00 | [n8n](../../Applications/cl01tl/n8n.md) | N8n Tasks | `0 0 6 * * *` |
    | 06:05 | [n8n](../../Applications/cl01tl/n8n.md) | N8n Tasks | `0 5 6 * * *` |
    | 06:10 | [navidrome](../../Applications/cl01tl/navidrome.md) | Navidrome Tasks | `0 10 6 * * *` |
    | 06:15 | [ntfy](../../Applications/cl01tl/ntfy.md) | Ntfy Tasks | `0 15 6 * * *` |
    | 06:20 | [ollama](../../Applications/pd05wd/ollama.md) | Ollama Tasks | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | Open-archiver Tasks | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | Paperless-ngx Tasks | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | Pocket-id-operator Tasks | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/cl01tl/postiz.md) | Postiz Tasks | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/cl01tl/radarr.md) | Radarr Tasks | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | Radarr-4k Tasks | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | Radarr-anime Tasks | `0 55 6 * * *` |

    ### Morning Backups (07:00 – 11:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | Radarr-standup Tasks | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | Reactive-resume Tasks | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/cl01tl/rybbit.md) | Rybbit Tasks | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/cl01tl/sonarr.md) | Sonarr Tasks | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | Sonarr-4k Tasks | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | Sonarr-anime Tasks | `0 25 7 * * *` |
    | 07:30 | [actual](../../Applications/cl01tl/actual.md) | VolSync Backups | `30 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | Sparkyfitness Tasks | `0 30 7 * * *` |
    | 07:35 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `35 7 * * *` |
    | 07:35 | [streamystats](../../Applications/cl01tl/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | Vaultwarden Tasks | `0 35 7 * * *` |
    | 07:40 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `40 7 * * *` |
    | 07:40 | [yamtrack](../../Applications/cl01tl/yamtrack.md) | Yamtrack Tasks | `0 40 7 * * *` |
    | 07:45 | [audiobookshelf](../../Applications/cl01tl/audiobookshelf.md) | VolSync Backups | `45 7 * * *` |
    | 07:50 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `50 7 * * *` |
    | 07:55 | [backrest](../../Applications/cl01tl/backrest.md) | VolSync Backups | `55 7 * * *` |
    | 08:00 | [bazarr](../../Applications/cl01tl/bazarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [dawarich](../../Applications/cl01tl/dawarich.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [foldergram](../../Applications/cl01tl/foldergram.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [freshrss](../../Applications/cl01tl/freshrss.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [gitea](../../Applications/ps10rp/gitea.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [languagetool](../../Applications/cl01tl/languagetool.md) | VolSync Backups | `15 9 * * *` |
    | 09:20 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `20 9 * * *` |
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
    | 10:15 | [memos](../../Applications/cl01tl/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 10:15 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `15 10 * * *` |
    | 10:20 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `20 10 * * *` |
    | 10:25 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | VolSync Backups | `25 10 * * *` |
    | 10:30 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:40 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `40 10 * * *` |
    | 10:45 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `45 10 * * *` |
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

    ### Afternoon & Evening (12:00 – 23:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 12:00 | [subwave](../../Applications/cl01tl/subwave.md) | VolSync Backups | `0 12 * * *` |
    | 12:05 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `5 12 * * *` |
    | 12:10 | [tdarr](../../Applications/cl01tl/tdarr.md) | VolSync Backups | `10 12 * * *` |
    | 12:15 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | [yubal](../../Applications/cl01tl/yubal.md) | VolSync Backups | `30 12 * * *` |
    | 15:10 | [outline](../../Applications/cl01tl/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:25 | [blocky](../../Applications/ps08rp/blocky.md) | Blocky Tasks | `0 25 15 * * *` |

=== "VolSync Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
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
    | 08:30 | [frigate](../../Applications/cl01tl/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [gitea](../../Applications/ps10rp/gitea.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grimmory](../../Applications/cl01tl/grimmory.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/cl01tl/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/cl01tl/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/cl01tl/immich.md) | VolSync Backups | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/cl01tl/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/cl01tl/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/cl01tl/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [languagetool](../../Applications/cl01tl/languagetool.md) | VolSync Backups | `15 9 * * *` |
    | 09:20 | [lidarr](../../Applications/cl01tl/lidarr.md) | VolSync Backups | `20 9 * * *` |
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
    | 10:30 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/cl01tl/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:40 | [prowlarr](../../Applications/cl01tl/prowlarr.md) | VolSync Backups | `40 10 * * *` |
    | 10:45 | [qbittorrent](../../Applications/cl01tl/qbittorrent.md) | VolSync Backups | `45 10 * * *` |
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
    | 12:15 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/cl01tl/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | [yubal](../../Applications/cl01tl/yubal.md) | VolSync Backups | `30 12 * * *` |

=== "Postgres Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:35 | [streamystats](../../Applications/cl01tl/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 10:15 | [memos](../../Applications/cl01tl/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 15:10 | [outline](../../Applications/cl01tl/outline.md) | Postgres Backups | `0 10 15 * * *` |

=== "System & App Tasks"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [donetick](../../Applications/cl01tl/donetick.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [gitea](../../Applications/ps10rp/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/cl01tl/kaneo.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/cl01tl/karakeep.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/cl01tl/komodo.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/cl01tl/librechat.md) | S3 Bucket Backups | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/cl01tl/memos.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/cl01tl/ntfy.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [openbao](../../Applications/cl01tl/openbao.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | S3 Backups (Synology NAS) | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Backblaze B2) | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/cl01tl/psmdb-operator.md) | S3 Backups (Raspberry Pi) | `0 0 * * *` |
    | 00:00 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | S3 Bucket Backups | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/cl01tl/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [affine](../../Applications/cl01tl/affine.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [garage](../../Applications/ps02sn/garage.md) | Garage Metadata Snapshots | `0 3 * * *` |
    | 03:00 | [outline](../../Applications/cl01tl/outline.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:00 | [stack](../../Applications/cl01tl/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 3 * * *` |
    | 03:05 | [web-assets](../../Applications/cl01tl/web-assets.md) | S3 Backups (Synology NAS) | `5 3 * * *` |
    | 04:00 | [openbao](../../Applications/cl01tl/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/cl01tl/talos.md) | S3 Bucket Backups | `0 4 * * *` |
    | 05:00 | [affine](../../Applications/cl01tl/affine.md) | Affine Tasks | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/cl01tl/dawarich.md) | Dawarich Tasks | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/cl01tl/donetick.md) | Donetick Tasks | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/cl01tl/freshrss.md) | Freshrss Tasks | `0 15 5 * * *` |
    | 05:20 | [gitea](../../Applications/ps10rp/gitea.md) | Gitea Tasks | `0 20 5 * * *` |
    | 05:25 | [grafana-operator](../../Applications/cl01tl/grafana-operator.md) | Grafana-operator Tasks | `0 25 5 * * *` |
    | 05:30 | [harbor](../../Applications/cl01tl/harbor.md) | Harbor Tasks | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/cl01tl/immich.md) | Immich Tasks | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/cl01tl/kaneo.md) | Kaneo Tasks | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/cl01tl/lidarr.md) | Lidarr Tasks | `0 45 5 * * *` |
    | 05:50 | [matrix-synapse](../../Applications/cl01tl/matrix-synapse.md) | Matrix-synapse Tasks | `0 50 5 * * *` |
    | 05:55 | [mealie](../../Applications/cl01tl/mealie.md) | Mealie Tasks | `0 55 5 * * *` |
    | 06:00 | [n8n](../../Applications/cl01tl/n8n.md) | N8n Tasks | `0 0 6 * * *` |
    | 06:05 | [n8n](../../Applications/cl01tl/n8n.md) | N8n Tasks | `0 5 6 * * *` |
    | 06:10 | [navidrome](../../Applications/cl01tl/navidrome.md) | Navidrome Tasks | `0 10 6 * * *` |
    | 06:15 | [ntfy](../../Applications/cl01tl/ntfy.md) | Ntfy Tasks | `0 15 6 * * *` |
    | 06:20 | [ollama](../../Applications/pd05wd/ollama.md) | Ollama Tasks | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/cl01tl/open-archiver.md) | Open-archiver Tasks | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/cl01tl/paperless-ngx.md) | Paperless-ngx Tasks | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/cl01tl/pocket-id-operator.md) | Pocket-id-operator Tasks | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/cl01tl/postiz.md) | Postiz Tasks | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/cl01tl/radarr.md) | Radarr Tasks | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/cl01tl/radarr-4k.md) | Radarr-4k Tasks | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/cl01tl/radarr-anime.md) | Radarr-anime Tasks | `0 55 6 * * *` |
    | 07:00 | [radarr-standup](../../Applications/cl01tl/radarr-standup.md) | Radarr-standup Tasks | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/cl01tl/reactive-resume.md) | Reactive-resume Tasks | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/cl01tl/rybbit.md) | Rybbit Tasks | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/cl01tl/sonarr.md) | Sonarr Tasks | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/cl01tl/sonarr-4k.md) | Sonarr-4k Tasks | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/cl01tl/sonarr-anime.md) | Sonarr-anime Tasks | `0 25 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/cl01tl/sparkyfitness.md) | Sparkyfitness Tasks | `0 30 7 * * *` |
    | 07:35 | [vaultwarden](../../Applications/cl01tl/vaultwarden.md) | Vaultwarden Tasks | `0 35 7 * * *` |
    | 07:40 | [yamtrack](../../Applications/cl01tl/yamtrack.md) | Yamtrack Tasks | `0 40 7 * * *` |
    | 15:25 | [blocky](../../Applications/ps08rp/blocky.md) | Blocky Tasks | `0 25 15 * * *` |
