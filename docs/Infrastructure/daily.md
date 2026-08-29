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
    | 00:00 | [cloudnative-pg](../Applications/cloudnative-pg.md) | Postgres Backups | `0 0 * * *` |
    | 00:00 | [gitea](../Applications/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../Applications/kaneo.md) | Kaneo Tasks | `0 0 * * *` |
    | 00:00 | [karakeep](../Applications/karakeep.md) | Karakeep Tasks | `0 0 * * *` |
    | 00:00 | [ntfy](../Applications/ntfy.md) | Ntfy Tasks | `0 0 * * *` |
    | 00:00 | [outline](../Applications/outline.md) | Outline Tasks | `0 0 * * *` |
    | 00:00 | [reactive-resume](../Applications/reactive-resume.md) | Reactive-resume Tasks | `0 0 * * *` |
    | 00:00 | [vaultwarden](../Applications/vaultwarden.md) | Postgres Backups | `0 0 0 * * *` |
    | 02:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 3 * * *` |
    | 04:00 | [openbao](../Applications/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 4 * * *` |

    ### Morning Backups (07:00 – 11:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:00 | [gitea](../Applications/gitea.md) | Postgres Backups | `0 0 7 * * *` |
    | 07:00 | [gitea](../Applications/gitea.md) | VolSync Backups | `0 0 7 * * *` |
    | 08:00 | [actual](../Applications/actual.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [foldergram](../Applications/foldergram.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [medialyze](../Applications/medialyze.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [postiz](../Applications/postiz.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [radarr-standup](../Applications/radarr-standup.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [tdarr](../Applications/tdarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [trek](../Applications/trek.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [freshrss](../Applications/freshrss.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [karakeep](../Applications/karakeep.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [music-grabber](../Applications/music-grabber.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [postiz](../Applications/postiz.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [tdarr](../Applications/tdarr.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [komodo](../Applications/komodo.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [navidrome](../Applications/navidrome.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [prowlarr](../Applications/prowlarr.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [rybbit](../Applications/rybbit.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [vaultwarden](../Applications/vaultwarden.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [backrest](../Applications/backrest.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [languagetool](../Applications/languagetool.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [ollama](../Applications/ollama.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [searxng](../Applications/searxng.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [yubal](../Applications/yubal.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [backrest](../Applications/backrest.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [grimmory](../Applications/grimmory.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [seerr](../Applications/seerr.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [bazarr](../Applications/bazarr.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [home-assistant](../Applications/home-assistant.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [lidarr](../Applications/lidarr.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [shelfmark](../Applications/shelfmark.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [houndarr](../Applications/houndarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [radarr](../Applications/radarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [sonarr](../Applications/sonarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [immich](../Applications/immich.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [radarr-4k](../Applications/radarr-4k.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [sonarr-4k](../Applications/sonarr-4k.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [jellyfin](../Applications/jellyfin.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [radarr-anime](../Applications/radarr-anime.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [sonarr-anime](../Applications/sonarr-anime.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `45 8 * * *` |
    | 08:45 | [sparkyfitness](../Applications/sparkyfitness.md) | VolSync Backups | `45 8 * * *` |
    | 08:47 | [frigate](../Applications/frigate.md) | VolSync Backups | `47 8 * * *` |

    ### Afternoon & Evening (12:00 – 23:59)
    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 14:05 | [pocket-id-operator](../Applications/pocket-id-operator.md) | Postgres Backups | `0 5 14 * * *` |
    | 14:10 | [dawarich](../Applications/dawarich.md) | Postgres Backups | `0 10 14 * * *` |
    | 14:15 | [navidrome](../Applications/navidrome.md) | Postgres Backups | `0 15 14 * * *` |
    | 14:15 | [ntfy](../Applications/ntfy.md) | Postgres Backups | `0 15 14 * * *` |
    | 14:20 | [freshrss](../Applications/freshrss.md) | Postgres Backups | `0 20 14 * * *` |
    | 14:30 | [grafana-operator](../Applications/grafana-operator.md) | Postgres Backups | `0 30 14 * * *` |
    | 14:35 | [harbor](../Applications/harbor.md) | Postgres Backups | `0 35 14 * * *` |
    | 14:40 | [immich](../Applications/immich.md) | Postgres Backups | `0 40 14 * * *` |
    | 14:50 | [komodo](../Applications/komodo.md) | Postgres Backups | `0 50 14 * * *` |
    | 14:55 | [lidarr](../Applications/lidarr.md) | Postgres Backups | `0 55 14 * * *` |
    | 15:00 | [matrix-synapse](../Applications/matrix-synapse.md) | Postgres Backups | `0 0 15 * * *` |
    | 15:05 | [ollama](../Applications/ollama.md) | Postgres Backups | `0 5 15 * * *` |
    | 15:10 | [outline](../Applications/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:15 | [paperless-ngx](../Applications/paperless-ngx.md) | Postgres Backups | `0 15 15 * * *` |
    | 15:20 | [postiz](../Applications/postiz.md) | Postgres Backups | `0 20 15 * * *` |
    | 15:25 | [blocky](../Applications/blocky.md) | Postgres Backups | `0 25 15 * * *` |
    | 15:25 | [radarr](../Applications/radarr.md) | Postgres Backups | `0 25 15 * * *` |
    | 15:30 | [radarr-4k](../Applications/radarr-4k.md) | Postgres Backups | `0 30 15 * * *` |
    | 15:30 | [radarr-anime](../Applications/radarr-anime.md) | Postgres Backups | `0 30 15 * * *` |
    | 15:35 | [radarr-standup](../Applications/radarr-standup.md) | Postgres Backups | `0 35 15 * * *` |
    | 15:45 | [rybbit](../Applications/rybbit.md) | Postgres Backups | `0 45 15 * * *` |
    | 15:50 | [sonarr](../Applications/sonarr.md) | Postgres Backups | `0 50 15 * * *` |
    | 15:55 | [sonarr-4k](../Applications/sonarr-4k.md) | Postgres Backups | `0 55 15 * * *` |
    | 16:00 | [sonarr-anime](../Applications/sonarr-anime.md) | Postgres Backups | `0 0 16 * * *` |
    | 16:00 | [sparkyfitness](../Applications/sparkyfitness.md) | Postgres Backups | `0 0 16 * * *` |
    | 16:10 | [yamtrack](../Applications/yamtrack.md) | Postgres Backups | `0 10 16 * * *` |
    | 16:20 | [kaneo](../Applications/kaneo.md) | Postgres Backups | `0 20 16 * * *` |
    | 18:20 | [reactive-resume](../Applications/reactive-resume.md) | Postgres Backups | `0 20 18 * * *` |

=== "VolSync Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 07:00 | [gitea](../Applications/gitea.md) | VolSync Backups | `0 0 7 * * *` |
    | 08:00 | [actual](../Applications/actual.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [foldergram](../Applications/foldergram.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [medialyze](../Applications/medialyze.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [postiz](../Applications/postiz.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [radarr-standup](../Applications/radarr-standup.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [tdarr](../Applications/tdarr.md) | VolSync Backups | `0 8 * * *` |
    | 08:00 | [trek](../Applications/trek.md) | VolSync Backups | `0 8 * * *` |
    | 08:05 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [freshrss](../Applications/freshrss.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [karakeep](../Applications/karakeep.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [music-grabber](../Applications/music-grabber.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [postiz](../Applications/postiz.md) | VolSync Backups | `5 8 * * *` |
    | 08:05 | [tdarr](../Applications/tdarr.md) | VolSync Backups | `5 8 * * *` |
    | 08:10 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [komodo](../Applications/komodo.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [navidrome](../Applications/navidrome.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [prowlarr](../Applications/prowlarr.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [rybbit](../Applications/rybbit.md) | VolSync Backups | `10 8 * * *` |
    | 08:10 | [vaultwarden](../Applications/vaultwarden.md) | VolSync Backups | `10 8 * * *` |
    | 08:15 | [backrest](../Applications/backrest.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [languagetool](../Applications/languagetool.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [ollama](../Applications/ollama.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [searxng](../Applications/searxng.md) | VolSync Backups | `15 8 * * *` |
    | 08:15 | [yubal](../Applications/yubal.md) | VolSync Backups | `15 8 * * *` |
    | 08:20 | [audiobookshelf](../Applications/audiobookshelf.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [backrest](../Applications/backrest.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [grimmory](../Applications/grimmory.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `20 8 * * *` |
    | 08:20 | [seerr](../Applications/seerr.md) | VolSync Backups | `20 8 * * *` |
    | 08:25 | [bazarr](../Applications/bazarr.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [home-assistant](../Applications/home-assistant.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [lidarr](../Applications/lidarr.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [qbittorrent](../Applications/qbittorrent.md) | VolSync Backups | `25 8 * * *` |
    | 08:25 | [shelfmark](../Applications/shelfmark.md) | VolSync Backups | `25 8 * * *` |
    | 08:30 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [houndarr](../Applications/houndarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [radarr](../Applications/radarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:30 | [sonarr](../Applications/sonarr.md) | VolSync Backups | `30 8 * * *` |
    | 08:35 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [immich](../Applications/immich.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [radarr-4k](../Applications/radarr-4k.md) | VolSync Backups | `35 8 * * *` |
    | 08:35 | [sonarr-4k](../Applications/sonarr-4k.md) | VolSync Backups | `35 8 * * *` |
    | 08:40 | [dawarich](../Applications/dawarich.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [jellyfin](../Applications/jellyfin.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [paperless-ngx](../Applications/paperless-ngx.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [radarr-anime](../Applications/radarr-anime.md) | VolSync Backups | `40 8 * * *` |
    | 08:40 | [sonarr-anime](../Applications/sonarr-anime.md) | VolSync Backups | `40 8 * * *` |
    | 08:45 | [matrix-synapse](../Applications/matrix-synapse.md) | VolSync Backups | `45 8 * * *` |
    | 08:45 | [sparkyfitness](../Applications/sparkyfitness.md) | VolSync Backups | `45 8 * * *` |
    | 08:47 | [frigate](../Applications/frigate.md) | VolSync Backups | `47 8 * * *` |

=== "Postgres Backups"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [cloudnative-pg](../Applications/cloudnative-pg.md) | Postgres Backups | `0 0 * * *` |
    | 00:00 | [vaultwarden](../Applications/vaultwarden.md) | Postgres Backups | `0 0 0 * * *` |
    | 07:00 | [gitea](../Applications/gitea.md) | Postgres Backups | `0 0 7 * * *` |
    | 14:05 | [pocket-id-operator](../Applications/pocket-id-operator.md) | Postgres Backups | `0 5 14 * * *` |
    | 14:10 | [dawarich](../Applications/dawarich.md) | Postgres Backups | `0 10 14 * * *` |
    | 14:15 | [navidrome](../Applications/navidrome.md) | Postgres Backups | `0 15 14 * * *` |
    | 14:15 | [ntfy](../Applications/ntfy.md) | Postgres Backups | `0 15 14 * * *` |
    | 14:20 | [freshrss](../Applications/freshrss.md) | Postgres Backups | `0 20 14 * * *` |
    | 14:30 | [grafana-operator](../Applications/grafana-operator.md) | Postgres Backups | `0 30 14 * * *` |
    | 14:35 | [harbor](../Applications/harbor.md) | Postgres Backups | `0 35 14 * * *` |
    | 14:40 | [immich](../Applications/immich.md) | Postgres Backups | `0 40 14 * * *` |
    | 14:50 | [komodo](../Applications/komodo.md) | Postgres Backups | `0 50 14 * * *` |
    | 14:55 | [lidarr](../Applications/lidarr.md) | Postgres Backups | `0 55 14 * * *` |
    | 15:00 | [matrix-synapse](../Applications/matrix-synapse.md) | Postgres Backups | `0 0 15 * * *` |
    | 15:05 | [ollama](../Applications/ollama.md) | Postgres Backups | `0 5 15 * * *` |
    | 15:10 | [outline](../Applications/outline.md) | Postgres Backups | `0 10 15 * * *` |
    | 15:15 | [paperless-ngx](../Applications/paperless-ngx.md) | Postgres Backups | `0 15 15 * * *` |
    | 15:20 | [postiz](../Applications/postiz.md) | Postgres Backups | `0 20 15 * * *` |
    | 15:25 | [blocky](../Applications/blocky.md) | Postgres Backups | `0 25 15 * * *` |
    | 15:25 | [radarr](../Applications/radarr.md) | Postgres Backups | `0 25 15 * * *` |
    | 15:30 | [radarr-4k](../Applications/radarr-4k.md) | Postgres Backups | `0 30 15 * * *` |
    | 15:30 | [radarr-anime](../Applications/radarr-anime.md) | Postgres Backups | `0 30 15 * * *` |
    | 15:35 | [radarr-standup](../Applications/radarr-standup.md) | Postgres Backups | `0 35 15 * * *` |
    | 15:45 | [rybbit](../Applications/rybbit.md) | Postgres Backups | `0 45 15 * * *` |
    | 15:50 | [sonarr](../Applications/sonarr.md) | Postgres Backups | `0 50 15 * * *` |
    | 15:55 | [sonarr-4k](../Applications/sonarr-4k.md) | Postgres Backups | `0 55 15 * * *` |
    | 16:00 | [sonarr-anime](../Applications/sonarr-anime.md) | Postgres Backups | `0 0 16 * * *` |
    | 16:00 | [sparkyfitness](../Applications/sparkyfitness.md) | Postgres Backups | `0 0 16 * * *` |
    | 16:10 | [yamtrack](../Applications/yamtrack.md) | Postgres Backups | `0 10 16 * * *` |
    | 16:20 | [kaneo](../Applications/kaneo.md) | Postgres Backups | `0 20 16 * * *` |
    | 18:20 | [reactive-resume](../Applications/reactive-resume.md) | Postgres Backups | `0 20 18 * * *` |

=== "System & App Tasks"

    | Time | Application | Job Type | Schedule |
    |---|---|---|---|
    | 00:00 | [gitea](../Applications/gitea.md) | Gitea Tasks | `0 0 * * *` |
    | 00:00 | [kaneo](../Applications/kaneo.md) | Kaneo Tasks | `0 0 * * *` |
    | 00:00 | [karakeep](../Applications/karakeep.md) | Karakeep Tasks | `0 0 * * *` |
    | 00:00 | [ntfy](../Applications/ntfy.md) | Ntfy Tasks | `0 0 * * *` |
    | 00:00 | [outline](../Applications/outline.md) | Outline Tasks | `0 0 * * *` |
    | 00:00 | [reactive-resume](../Applications/reactive-resume.md) | Reactive-resume Tasks | `0 0 * * *` |
    | 02:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 2 * * *` |
    | 03:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 3 * * *` |
    | 04:00 | [openbao](../Applications/openbao.md) | Openbao Tasks | `0 4 * * *` |
    | 04:00 | [talos](../Applications/talos.md) | Talos Tasks | `0 4 * * *` |
