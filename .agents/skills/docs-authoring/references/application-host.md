# Host Application Page Template (`docs/Applications/<host>/<app>.md`)

Pages under `docs/docs/Applications/<host>/` (such as `ps02sn`, `ps08rp`, `ps09rp`, `ps10rp`, `pd05wd`) document standalone Docker Compose or systemd services deployed under `infrastructure/hosts/<host>/<app>/`.

## Automation Rules

- **Schedules**: `## Schedules & Backups` is automatically updated by `mise run sync:schedules`.
- **Service Configuration & Sources**: Maintained declaratively in the markdown file to reflect `infrastructure/hosts/<host>/<app>/compose.yaml`.

## Reference Template

```markdown
---
title: <Service Display Name>
description: <Brief summary of the service on <host>>
icon: <simple/<brand> or material/<icon>>
---

<h1 align="center"><Service Display Name></h1>

<figure markdown="span">
  ![<Service Display Name>](/images/logos/<app>.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption><Caption describing the service on <host>.></figcaption>
</figure>

</br>

## Notes

<Overview of the service's role on `<host>`, how it integrates with the rest of the homelab, and any networking, storage, or hardware specifics.>

### <Architectural Subsections> _(Optional)_

- **<Component / Port>**: <Details>

## Service Configuration

- **Host**: `<host>`
- **Compose Location**: `infrastructure/hosts/<host>/<app>`
- **Containers**:
    - `<container-name>`:
        - **Image**: `<image>:<tag>`
        - **Port**: `<port>`
        - **Volumes**:
            - `<host-path>:<container-path>`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `<image>`
- **Upstream Repository**: [<repo-name>](https://github.com/<org>/<repo>)
```
