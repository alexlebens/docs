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
    | 00:00 | [affine](../../Applications/affine.md) | Affine Tasks | `0 0 * * *` |
    | 00:00 | [cloudnative-pg](../../Applications/cloudnative-pg.md) | Postgres Backups | `0 0 * * *` |
    | 00:00 | [donetick](../../Applications/donetick.md) | Donetick Tasks | `0 0 * * *` |
    | 00:00 | [gitea](../../Applications/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/kaneo.md) | Kaneo Tasks | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/karakeep.md) | Karakeep Tasks | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/komodo.md) | Komodo Tasks | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/librechat.md) | Librechat Tasks | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/memos.md) | Memos Tasks | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/ntfy.md) | Ntfy Tasks | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/open-archiver.md) | Open-archiver Tasks | `0 0 * * *` |
    | 00:00 | [outline](../../Applications/outline.md) | Outline Tasks | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/psmdb-operator.md) | Psmdb-operator Tasks | `0 0 * * *` |
    | 00:00 | [reactive-resume](../../Applications/reactive-resume.md) | Reactive-resume Tasks | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [stack](../../Applications/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 3 * * *` |
    | 04:00 | [openbao](../../Applications/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 4 * * *` |
    | 05:00 | [affine](../../Applications/affine.md) | Postgres Backups | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/dawarich.md) | Postgres Backups | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/donetick.md) | Postgres Backups | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/freshrss.md) | Postgres Backups | `0 15 5 * * *` |
    | 05:20 | [gitea](../../Applications/gitea.md) | Postgres Backups | `0 20 5 * * *` |
    | 05:25 | [grafana-operator](../../Applications/grafana-operator.md) | Postgres Backups | `0 25 5 * * *` |
    | 05:30 | [harbor](../../Applications/harbor.md) | Postgres Backups | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/immich.md) | Postgres Backups | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/kaneo.md) | Postgres Backups | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/lidarr.md) | Postgres Backups | `0 45 5 * * *` |
    | 05:50 | [matrix-synapse](../../Applications/matrix-synapse.md) | Postgres Backups | `0 50 5 * * *` |
    | 05:55 | [mealie](../../Applications/mealie.md) | Postgres Backups | `0 55 5 * * *` |
    | 06:00 | [n8n](../../Applications/n8n.md) | Postgres Backups | `0 0 6 * * *` |
    | 06:05 | [n8n](../../Applications/n8n.md) | Postgres Backups | `0 5 6 * * *` |
    | 06:10 | [navidrome](../../Applications/navidrome.md) | Postgres Backups | `0 10 6 * * *` |
    | 06:15 | [ntfy](../../Applications/ntfy.md) | Postgres Backups | `0 15 6 * * *` |
    | 06:20 | [ollama](../../Applications/ollama.md) | Postgres Backups | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/open-archiver.md) | Postgres Backups | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/paperless-ngx.md) | Postgres Backups | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/pocket-id-operator.md) | Postgres Backups | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/postiz.md) | Postgres Backups | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/radarr.md) | Postgres Backups | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/radarr-4k.md) | Postgres Backups | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/radarr-anime.md) | Postgres Backups | `0 55 6 * * *` |

    ### Morning Backups (07:00 – 11:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:00 | [radarr-standup](../../Applications/radarr-standup.md) | Postgres Backups | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/reactive-resume.md) | Postgres Backups | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/rybbit.md) | Postgres Backups | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/sonarr.md) | Postgres Backups | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/sonarr-4k.md) | Postgres Backups | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/sonarr-anime.md) | Postgres Backups | `0 25 7 * * *` |
    | 07:30 | [actual](../../Applications/actual.md) | VolSync Backups | `30 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/sparkyfitness.md) | Postgres Backups | `0 30 7 * * *` |
    | 07:35 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `35 7 * * *` |
    | 07:35 | [streamystats](../../Applications/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | [vaultwarden](../../Applications/vaultwarden.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:40 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `40 7 * * *` |
    | 07:40 | [yamtrack](../../Applications/yamtrack.md) | Postgres Backups | `0 40 7 * * *` |
    | 07:45 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `45 7 * * *` |
    | 07:50 | [backrest](../../Applications/backrest.md) | VolSync Backups | `50 7 * * *` |
    | 07:55 | [backrest](../../Applications/backrest.md) | VolSync Backups | `55 7 * * *` |
    | 08:00 | [bazarr](../../Applications/bazarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [foldergram](../../Applications/foldergram.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [freshrss](../../Applications/freshrss.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [frigate](../../Applications/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [gitea](../../Applications/gitea.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grimmory](../../Applications/grimmory.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/immich.md) | VolSync Backups | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [languagetool](../../Applications/languagetool.md) | VolSync Backups | `15 9 * * *` |
    | 09:20 | [lidarr](../../Applications/lidarr.md) | VolSync Backups | `20 9 * * *` |
    | 09:25 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `25 9 * * *` |
    | 09:30 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `30 9 * * *` |
    | 09:35 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `35 9 * * *` |
    | 09:40 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `40 9 * * *` |
    | 09:45 | [mealie](../../Applications/mealie.md) | VolSync Backups | `45 9 * * *` |
    | 09:50 | [medialyze](../../Applications/medialyze.md) | VolSync Backups | `50 9 * * *` |
    | 09:55 | [music-grabber](../../Applications/music-grabber.md) | VolSync Backups | `55 9 * * *` |
    | 10:00 | [n8n](../../Applications/n8n.md) | VolSync Backups | `0 10 * * *` |
    | 10:05 | [navidrome](../../Applications/navidrome.md) | VolSync Backups | `5 10 * * *` |
    | 10:10 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `10 10 * * *` |
    | 10:15 | [memos](../../Applications/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 10:15 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `15 10 * * *` |
    | 10:20 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `20 10 * * *` |
    | 10:25 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `25 10 * * *` |
    | 10:30 | [postiz](../../Applications/postiz.md) | VolSync Backups | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:40 | [prowlarr](../../Applications/prowlarr.md) | VolSync Backups | `40 10 * * *` |
    | 10:45 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `45 10 * * *` |
    | 10:50 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `50 10 * * *` |
    | 10:55 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `55 10 * * *` |
    | 11:00 | [radarr](../../Applications/radarr.md) | VolSync Backups | `0 11 * * *` |
    | 11:05 | [radarr-4k](../../Applications/radarr-4k.md) | VolSync Backups | `5 11 * * *` |
    | 11:10 | [radarr-anime](../../Applications/radarr-anime.md) | VolSync Backups | `10 11 * * *` |
    | 11:15 | [radarr-standup](../../Applications/radarr-standup.md) | VolSync Backups | `15 11 * * *` |
    | 11:20 | [rybbit](../../Applications/rybbit.md) | VolSync Backups | `20 11 * * *` |
    | 11:25 | [searxng](../../Applications/searxng.md) | VolSync Backups | `25 11 * * *` |
    | 11:30 | [seerr](../../Applications/seerr.md) | VolSync Backups | `30 11 * * *` |
    | 11:35 | [shelfmark](../../Applications/shelfmark.md) | VolSync Backups | `35 11 * * *` |
    | 11:40 | [sonarr](../../Applications/sonarr.md) | VolSync Backups | `40 11 * * *` |
    | 11:45 | [sonarr-4k](../../Applications/sonarr-4k.md) | VolSync Backups | `45 11 * * *` |
    | 11:50 | [sonarr-anime](../../Applications/sonarr-anime.md) | VolSync Backups | `50 11 * * *` |
    | 11:55 | [sparkyfitness](../../Applications/sparkyfitness.md) | VolSync Backups | `55 11 * * *` |

    ### Afternoon & Evening (12:00 – 23:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 12:00 | [subwave](../../Applications/subwave.md) | VolSync Backups | `0 12 * * *` |
    | 12:05 | [tdarr](../../Applications/tdarr.md) | VolSync Backups | `5 12 * * *` |
    | 12:10 | [tdarr](../../Applications/tdarr.md) | VolSync Backups | `10 12 * * *` |
    | 12:15 | [trek](../../Applications/trek.md) | VolSync Backups | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [vaultwarden](../../Applications/vaultwarden.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | [yubal](../../Applications/yubal.md) | VolSync Backups | `30 12 * * *` |
    | 15:10 | [outline](../../Applications/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:25 | [blocky](../../Applications/blocky.md) | Postgres Backups | `0 25 15 * * *` |

=== "VolSync Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:30 | [actual](../../Applications/actual.md) | VolSync Backups | `30 7 * * *` |
    | 07:35 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `35 7 * * *` |
    | 07:40 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `40 7 * * *` |
    | 07:45 | [audiobookshelf](../../Applications/audiobookshelf.md) | VolSync Backups | `45 7 * * *` |
    | 07:50 | [backrest](../../Applications/backrest.md) | VolSync Backups | `50 7 * * *` |
    | 07:55 | [backrest](../../Applications/backrest.md) | VolSync Backups | `55 7 * * *` |
    | 08:00 | [bazarr](../../Applications/bazarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [dawarich](../../Applications/dawarich.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [foldergram](../../Applications/foldergram.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [freshrss](../../Applications/freshrss.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [frigate](../../Applications/frigate.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [gitea](../../Applications/gitea.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [grimmory](../../Applications/grimmory.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [home-assistant](../../Applications/home-assistant.md) | VolSync Backups | `45 8 * * *` |
    | 08:50 | [houndarr](../../Applications/houndarr.md) | VolSync Backups | `50 8 * * *` |
    | 08:55 | [immich](../../Applications/immich.md) | VolSync Backups | `55 8 * * *` |
    | 09:00 | [jellyfin](../../Applications/jellyfin.md) | VolSync Backups | `0 9 * * *` |
    | 09:05 | [karakeep](../../Applications/karakeep.md) | VolSync Backups | `5 9 * * *` |
    | 09:10 | [komodo](../../Applications/komodo.md) | VolSync Backups | `10 9 * * *` |
    | 09:15 | [languagetool](../../Applications/languagetool.md) | VolSync Backups | `15 9 * * *` |
    | 09:20 | [lidarr](../../Applications/lidarr.md) | VolSync Backups | `20 9 * * *` |
    | 09:25 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `25 9 * * *` |
    | 09:30 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `30 9 * * *` |
    | 09:35 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `35 9 * * *` |
    | 09:40 | [matrix-synapse](../../Applications/matrix-synapse.md) | VolSync Backups | `40 9 * * *` |
    | 09:45 | [mealie](../../Applications/mealie.md) | VolSync Backups | `45 9 * * *` |
    | 09:50 | [medialyze](../../Applications/medialyze.md) | VolSync Backups | `50 9 * * *` |
    | 09:55 | [music-grabber](../../Applications/music-grabber.md) | VolSync Backups | `55 9 * * *` |
    | 10:00 | [n8n](../../Applications/n8n.md) | VolSync Backups | `0 10 * * *` |
    | 10:05 | [navidrome](../../Applications/navidrome.md) | VolSync Backups | `5 10 * * *` |
    | 10:10 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `10 10 * * *` |
    | 10:15 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `15 10 * * *` |
    | 10:20 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `20 10 * * *` |
    | 10:25 | [paperless-ngx](../../Applications/paperless-ngx.md) | VolSync Backups | `25 10 * * *` |
    | 10:30 | [postiz](../../Applications/postiz.md) | VolSync Backups | `30 10 * * *` |
    | 10:35 | [postiz](../../Applications/postiz.md) | VolSync Backups | `35 10 * * *` |
    | 10:40 | [prowlarr](../../Applications/prowlarr.md) | VolSync Backups | `40 10 * * *` |
    | 10:45 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `45 10 * * *` |
    | 10:50 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `50 10 * * *` |
    | 10:55 | [qbittorrent](../../Applications/qbittorrent.md) | VolSync Backups | `55 10 * * *` |
    | 11:00 | [radarr](../../Applications/radarr.md) | VolSync Backups | `0 11 * * *` |
    | 11:05 | [radarr-4k](../../Applications/radarr-4k.md) | VolSync Backups | `5 11 * * *` |
    | 11:10 | [radarr-anime](../../Applications/radarr-anime.md) | VolSync Backups | `10 11 * * *` |
    | 11:15 | [radarr-standup](../../Applications/radarr-standup.md) | VolSync Backups | `15 11 * * *` |
    | 11:20 | [rybbit](../../Applications/rybbit.md) | VolSync Backups | `20 11 * * *` |
    | 11:25 | [searxng](../../Applications/searxng.md) | VolSync Backups | `25 11 * * *` |
    | 11:30 | [seerr](../../Applications/seerr.md) | VolSync Backups | `30 11 * * *` |
    | 11:35 | [shelfmark](../../Applications/shelfmark.md) | VolSync Backups | `35 11 * * *` |
    | 11:40 | [sonarr](../../Applications/sonarr.md) | VolSync Backups | `40 11 * * *` |
    | 11:45 | [sonarr-4k](../../Applications/sonarr-4k.md) | VolSync Backups | `45 11 * * *` |
    | 11:50 | [sonarr-anime](../../Applications/sonarr-anime.md) | VolSync Backups | `50 11 * * *` |
    | 11:55 | [sparkyfitness](../../Applications/sparkyfitness.md) | VolSync Backups | `55 11 * * *` |
    | 12:00 | [subwave](../../Applications/subwave.md) | VolSync Backups | `0 12 * * *` |
    | 12:05 | [tdarr](../../Applications/tdarr.md) | VolSync Backups | `5 12 * * *` |
    | 12:10 | [tdarr](../../Applications/tdarr.md) | VolSync Backups | `10 12 * * *` |
    | 12:15 | [trek](../../Applications/trek.md) | VolSync Backups | `15 12 * * *` |
    | 12:20 | [trek](../../Applications/trek.md) | VolSync Backups | `20 12 * * *` |
    | 12:25 | [vaultwarden](../../Applications/vaultwarden.md) | VolSync Backups | `25 12 * * *` |
    | 12:30 | [yubal](../../Applications/yubal.md) | VolSync Backups | `30 12 * * *` |

=== "Postgres Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [cloudnative-pg](../../Applications/cloudnative-pg.md) | Postgres Backups | `0 0 * * *` |
    | 05:00 | [affine](../../Applications/affine.md) | Postgres Backups | `0 0 5 * * *` |
    | 05:05 | [dawarich](../../Applications/dawarich.md) | Postgres Backups | `0 5 5 * * *` |
    | 05:10 | [donetick](../../Applications/donetick.md) | Postgres Backups | `0 10 5 * * *` |
    | 05:15 | [freshrss](../../Applications/freshrss.md) | Postgres Backups | `0 15 5 * * *` |
    | 05:20 | [gitea](../../Applications/gitea.md) | Postgres Backups | `0 20 5 * * *` |
    | 05:25 | [grafana-operator](../../Applications/grafana-operator.md) | Postgres Backups | `0 25 5 * * *` |
    | 05:30 | [harbor](../../Applications/harbor.md) | Postgres Backups | `0 30 5 * * *` |
    | 05:35 | [immich](../../Applications/immich.md) | Postgres Backups | `0 35 5 * * *` |
    | 05:40 | [kaneo](../../Applications/kaneo.md) | Postgres Backups | `0 40 5 * * *` |
    | 05:45 | [lidarr](../../Applications/lidarr.md) | Postgres Backups | `0 45 5 * * *` |
    | 05:50 | [matrix-synapse](../../Applications/matrix-synapse.md) | Postgres Backups | `0 50 5 * * *` |
    | 05:55 | [mealie](../../Applications/mealie.md) | Postgres Backups | `0 55 5 * * *` |
    | 06:00 | [n8n](../../Applications/n8n.md) | Postgres Backups | `0 0 6 * * *` |
    | 06:05 | [n8n](../../Applications/n8n.md) | Postgres Backups | `0 5 6 * * *` |
    | 06:10 | [navidrome](../../Applications/navidrome.md) | Postgres Backups | `0 10 6 * * *` |
    | 06:15 | [ntfy](../../Applications/ntfy.md) | Postgres Backups | `0 15 6 * * *` |
    | 06:20 | [ollama](../../Applications/ollama.md) | Postgres Backups | `0 20 6 * * *` |
    | 06:25 | [open-archiver](../../Applications/open-archiver.md) | Postgres Backups | `0 25 6 * * *` |
    | 06:30 | [paperless-ngx](../../Applications/paperless-ngx.md) | Postgres Backups | `0 30 6 * * *` |
    | 06:35 | [pocket-id-operator](../../Applications/pocket-id-operator.md) | Postgres Backups | `0 35 6 * * *` |
    | 06:40 | [postiz](../../Applications/postiz.md) | Postgres Backups | `0 40 6 * * *` |
    | 06:45 | [radarr](../../Applications/radarr.md) | Postgres Backups | `0 45 6 * * *` |
    | 06:50 | [radarr-4k](../../Applications/radarr-4k.md) | Postgres Backups | `0 50 6 * * *` |
    | 06:55 | [radarr-anime](../../Applications/radarr-anime.md) | Postgres Backups | `0 55 6 * * *` |
    | 07:00 | [radarr-standup](../../Applications/radarr-standup.md) | Postgres Backups | `0 0 7 * * *` |
    | 07:05 | [reactive-resume](../../Applications/reactive-resume.md) | Postgres Backups | `0 5 7 * * *` |
    | 07:10 | [rybbit](../../Applications/rybbit.md) | Postgres Backups | `0 10 7 * * *` |
    | 07:15 | [sonarr](../../Applications/sonarr.md) | Postgres Backups | `0 15 7 * * *` |
    | 07:20 | [sonarr-4k](../../Applications/sonarr-4k.md) | Postgres Backups | `0 20 7 * * *` |
    | 07:25 | [sonarr-anime](../../Applications/sonarr-anime.md) | Postgres Backups | `0 25 7 * * *` |
    | 07:30 | [sparkyfitness](../../Applications/sparkyfitness.md) | Postgres Backups | `0 30 7 * * *` |
    | 07:35 | [streamystats](../../Applications/streamystats.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:35 | [vaultwarden](../../Applications/vaultwarden.md) | Postgres Backups | `0 35 7 * * *` |
    | 07:40 | [yamtrack](../../Applications/yamtrack.md) | Postgres Backups | `0 40 7 * * *` |
    | 10:15 | [memos](../../Applications/memos.md) | Postgres Backups | `0 15 10 * * *` |
    | 15:10 | [outline](../../Applications/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:25 | [blocky](../../Applications/blocky.md) | Postgres Backups | `0 25 15 * * *` |

=== "System & App Tasks"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [affine](../../Applications/affine.md) | Affine Tasks | `0 0 * * *` |
    | 00:00 | [donetick](../../Applications/donetick.md) | Donetick Tasks | `0 0 * * *` |
    | 00:00 | [gitea](../../Applications/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../../Applications/kaneo.md) | Kaneo Tasks | `0 0 * * *` |
    | 00:00 | [karakeep](../../Applications/karakeep.md) | Karakeep Tasks | `0 0 * * *` |
    | 00:00 | [komodo](../../Applications/komodo.md) | Komodo Tasks | `0 0 * * *` |
    | 00:00 | [librechat](../../Applications/librechat.md) | Librechat Tasks | `0 0 * * *` |
    | 00:00 | [memos](../../Applications/memos.md) | Memos Tasks | `0 0 * * *` |
    | 00:00 | [ntfy](../../Applications/ntfy.md) | Ntfy Tasks | `0 0 * * *` |
    | 00:00 | [open-archiver](../../Applications/open-archiver.md) | Open-archiver Tasks | `0 0 * * *` |
    | 00:00 | [outline](../../Applications/outline.md) | Outline Tasks | `0 0 * * *` |
    | 00:00 | [psmdb-operator](../../Applications/psmdb-operator.md) | Psmdb-operator Tasks | `0 0 * * *` |
    | 00:00 | [reactive-resume](../../Applications/reactive-resume.md) | Reactive-resume Tasks | `0 0 * * *` |
    | 02:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [stack](../../Applications/stack.md) | Stack Tasks | `0 3 * * *` |
    | 03:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 3 * * *` |
    | 04:00 | [openbao](../../Applications/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../../Applications/talos.md) | Talos Tasks | `0 4 * * *` |
