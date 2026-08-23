---
title: Daily Jobs
description: Cron Jobs running each day
icon: material/calendar-today
---

<h1 align="center">Daily Jobs</h1>

| Time  | Application        | Job Type              | Cron Expression |
| ----- | ------------------ | --------------------- | --------------- |
| 00:00 | cloudnative-pg     | Postgres Backups      | `0 0 * * *`     |
| 00:00 | cloudnative-pg     | Postgres Backups      | `0 0 * * *`     |
| 00:00 | gitea              | Gitea Tasks           | `0 0 * * *`     |
| 00:00 | gitea              | Gitea Tasks           | `0 0 * * *`     |
| 00:00 | kaneo              | Kaneo Tasks           | `0 0 * * *`     |
| 00:00 | kaneo              | Kaneo Tasks           | `0 0 * * *`     |
| 00:00 | karakeep           | Karakeep Tasks        | `0 0 * * *`     |
| 00:00 | karakeep           | Karakeep Tasks        | `0 0 * * *`     |
| 00:00 | ntfy               | Ntfy Tasks            | `0 0 * * *`     |
| 00:00 | outline            | Outline Tasks         | `0 0 * * *`     |
| 00:00 | outline            | Outline Tasks         | `0 0 * * *`     |
| 00:00 | reactive-resume    | Reactive-resume Tasks | `0 0 * * *`     |
| 00:00 | reactive-resume    | Reactive-resume Tasks | `0 0 * * *`     |
| 00:00 | vaultwarden        | Postgres Backups      | `0 0 0 * * *`   |
| 02:00 | talos              | Talos Tasks           | `0 2 * * *`     |
| 03:00 | talos              | Talos Tasks           | `0 3 * * *`     |
| 04:00 | openbao            | Openbao Tasks         | `0 4 * * *`     |
| 04:00 | talos              | Talos Tasks           | `0 4 * * *`     |
| 07:00 | gitea              | Postgres Backups      | `0 0 7 * * *`   |
| 07:00 | gitea              | VolSync Backups       | `0 0 7 * * *`   |
| 08:00 | actual             | VolSync Backups       | `0 8 * * *`     |
| 08:00 | foldergram         | VolSync Backups       | `0 8 * * *`     |
| 08:00 | medialyze          | VolSync Backups       | `0 8 * * *`     |
| 08:00 | postiz             | VolSync Backups       | `0 8 * * *`     |
| 08:00 | radarr-standup     | VolSync Backups       | `0 8 * * *`     |
| 08:00 | tdarr              | VolSync Backups       | `0 8 * * *`     |
| 08:00 | trek               | VolSync Backups       | `0 8 * * *`     |
| 08:00 | trek               | VolSync Backups       | `0 8 * * *`     |
| 08:05 | audiobookshelf     | VolSync Backups       | `5 8 * * *`     |
| 08:05 | freshrss           | VolSync Backups       | `5 8 * * *`     |
| 08:05 | karakeep           | VolSync Backups       | `5 8 * * *`     |
| 08:05 | music-grabber      | VolSync Backups       | `5 8 * * *`     |
| 08:05 | postiz             | VolSync Backups       | `5 8 * * *`     |
| 08:05 | tdarr              | VolSync Backups       | `5 8 * * *`     |
| 08:10 | audiobookshelf     | VolSync Backups       | `10 8 * * *`    |
| 08:10 | komodo             | VolSync Backups       | `10 8 * * *`    |
| 08:10 | navidrome          | VolSync Backups       | `10 8 * * *`    |
| 08:10 | prowlarr           | VolSync Backups       | `10 8 * * *`    |
| 08:10 | rybbit             | VolSync Backups       | `10 8 * * *`    |
| 08:10 | vaultwarden        | VolSync Backups       | `10 8 * * *`    |
| 08:15 | backrest           | VolSync Backups       | `15 8 * * *`    |
| 08:15 | languagetool       | VolSync Backups       | `15 8 * * *`    |
| 08:15 | ollama             | VolSync Backups       | `15 8 * * *`    |
| 08:15 | qbittorrent        | VolSync Backups       | `15 8 * * *`    |
| 08:15 | searxng            | VolSync Backups       | `15 8 * * *`    |
| 08:15 | yubal              | VolSync Backups       | `15 8 * * *`    |
| 08:20 | audiobookshelf     | VolSync Backups       | `20 8 * * *`    |
| 08:20 | backrest           | VolSync Backups       | `20 8 * * *`    |
| 08:20 | grimmory           | VolSync Backups       | `20 8 * * *`    |
| 08:20 | qbittorrent        | VolSync Backups       | `20 8 * * *`    |
| 08:20 | seerr              | VolSync Backups       | `20 8 * * *`    |
| 08:25 | bazarr             | VolSync Backups       | `25 8 * * *`    |
| 08:25 | home-assistant     | VolSync Backups       | `25 8 * * *`    |
| 08:25 | lidarr             | VolSync Backups       | `25 8 * * *`    |
| 08:25 | paperless-ngx      | VolSync Backups       | `25 8 * * *`    |
| 08:25 | qbittorrent        | VolSync Backups       | `25 8 * * *`    |
| 08:25 | shelfmark          | VolSync Backups       | `25 8 * * *`    |
| 08:30 | dawarich           | VolSync Backups       | `30 8 * * *`    |
| 08:30 | houndarr           | VolSync Backups       | `30 8 * * *`    |
| 08:30 | matrix-synapse     | VolSync Backups       | `30 8 * * *`    |
| 08:30 | paperless-ngx      | VolSync Backups       | `30 8 * * *`    |
| 08:30 | radarr             | VolSync Backups       | `30 8 * * *`    |
| 08:30 | sonarr             | VolSync Backups       | `30 8 * * *`    |
| 08:35 | dawarich           | VolSync Backups       | `35 8 * * *`    |
| 08:35 | immich             | VolSync Backups       | `35 8 * * *`    |
| 08:35 | matrix-synapse     | VolSync Backups       | `35 8 * * *`    |
| 08:35 | paperless-ngx      | VolSync Backups       | `35 8 * * *`    |
| 08:35 | radarr-4k          | VolSync Backups       | `35 8 * * *`    |
| 08:35 | sonarr-4k          | VolSync Backups       | `35 8 * * *`    |
| 08:40 | dawarich           | VolSync Backups       | `40 8 * * *`    |
| 08:40 | jellyfin           | VolSync Backups       | `40 8 * * *`    |
| 08:40 | matrix-synapse     | VolSync Backups       | `40 8 * * *`    |
| 08:40 | paperless-ngx      | VolSync Backups       | `40 8 * * *`    |
| 08:40 | radarr-anime       | VolSync Backups       | `40 8 * * *`    |
| 08:40 | sonarr-anime       | VolSync Backups       | `40 8 * * *`    |
| 08:45 | matrix-synapse     | VolSync Backups       | `45 8 * * *`    |
| 08:45 | sparkyfitness      | VolSync Backups       | `45 8 * * *`    |
| 08:47 | frigate            | VolSync Backups       | `47 8 * * *`    |
| 14:05 | pocket-id-operator | Postgres Backups      | `0 5 14 * * *`  |
| 14:10 | dawarich           | Postgres Backups      | `0 10 14 * * *` |
| 14:15 | navidrome          | Postgres Backups      | `0 15 14 * * *` |
| 14:15 | ntfy               | Postgres Backups      | `0 15 14 * * *` |
| 14:20 | freshrss           | Postgres Backups      | `0 20 14 * * *` |
| 14:30 | grafana-operator   | Postgres Backups      | `0 30 14 * * *` |
| 14:35 | harbor             | Postgres Backups      | `0 35 14 * * *` |
| 14:40 | immich             | Postgres Backups      | `0 40 14 * * *` |
| 14:50 | komodo             | Postgres Backups      | `0 50 14 * * *` |
| 14:55 | lidarr             | Postgres Backups      | `0 55 14 * * *` |
| 15:00 | matrix-synapse     | Postgres Backups      | `0 0 15 * * *`  |
| 15:05 | ollama             | Postgres Backups      | `0 5 15 * * *`  |
| 15:10 | outline            | Postgres Backups      | `0 10 15 * * *` |
| 15:15 | paperless-ngx      | Postgres Backups      | `0 15 15 * * *` |
| 15:20 | postiz             | Postgres Backups      | `0 20 15 * * *` |
| 15:25 | blocky             | Postgres Backups      | `0 25 15 * * *` |
| 15:25 | radarr             | Postgres Backups      | `0 25 15 * * *` |
| 15:30 | radarr-4k          | Postgres Backups      | `0 30 15 * * *` |
| 15:30 | radarr-anime       | Postgres Backups      | `0 30 15 * * *` |
| 15:35 | radarr-standup     | Postgres Backups      | `0 35 15 * * *` |
| 15:45 | rybbit             | Postgres Backups      | `0 45 15 * * *` |
| 15:50 | sonarr             | Postgres Backups      | `0 50 15 * * *` |
| 15:55 | sonarr-4k          | Postgres Backups      | `0 55 15 * * *` |
| 16:00 | sonarr-anime       | Postgres Backups      | `0 0 16 * * *`  |
| 16:00 | sparkyfitness      | Postgres Backups      | `0 0 16 * * *`  |
| 16:10 | yamtrack           | Postgres Backups      | `0 10 16 * * *` |
| 16:20 | kaneo              | Postgres Backups      | `0 20 16 * * *` |
| 18:20 | reactive-resume    | Postgres Backups      | `0 20 18 * * *` |
