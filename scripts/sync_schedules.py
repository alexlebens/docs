# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
#     "croniter",
#     "ics",
# ]
# ///

import json
import os
import re
import uuid
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

try:
    from croniter import croniter
except ImportError:
    print("Please install croniter: pip install croniter")
    exit(1)

try:
    from ics import Event
except ImportError:
    print("Please install ics: pip install ics")
    exit(1)


SCRIPT_DIR = Path(__file__).resolve().parent
DOCS_DIR = Path(os.environ.get("DOCS_DIR", SCRIPT_DIR.parent)).resolve()
INFRA_DIR = Path(os.environ.get("INFRA_DIR", DOCS_DIR.parent / "infrastructure")).resolve()
OUT_DIR = DOCS_DIR / "docs" / "Infrastructure" / "Schedule"
APPS_DOCS_DIR = DOCS_DIR / "docs" / "Applications"


def get_function_name(file_path, context):
    path_lower = file_path.lower()
    context_lower = context.lower()

    if "postgres" in path_lower or "cloudnative-pg" in path_lower or "postgres" in context_lower:
        return "Postgres Backups"
    elif "volsync" in path_lower or "volsync" in context_lower:
        return "VolSync Backups"
    elif "s3" in context_lower or "s3-bucket" in path_lower:
        if "tier d" in context_lower or "backblaze" in context_lower:
            return "S3 Backups (Backblaze B2)"
        elif "tier a" in context_lower or "synology" in context_lower:
            return "S3 Backups (Synology NAS)"
        elif "tier b" in context_lower:
            return "S3 Backups (Talos K8s)"
        elif "tier c" in context_lower:
            return "S3 Backups (Raspberry Pi)"
        return "S3 Bucket Backups"
    else:
        parts = file_path.split(os.sep)
        if "helm" in parts:
            idx = parts.index("helm")
            if idx + 1 < len(parts):
                app_name = parts[idx + 1]
                return f"{app_name.capitalize()} Tasks"

        return "Other Tasks"


def find_schedules():
    schedules = []

    for root_dir in ["clusters", "hosts"]:
        search_dir = INFRA_DIR / root_dir
        if not search_dir.exists():
            continue

        for dirpath, _, filenames in os.walk(search_dir):
            for file in filenames:
                if file.endswith(".yaml") or file.endswith(".yml"):
                    full_path = os.path.join(dirpath, file)
                    rel_path = os.path.relpath(full_path, INFRA_DIR)
                    with open(full_path, "r") as f:
                        lines = f.readlines()

                    context = ""
                    top_section = ""
                    sub_context = ""
                    for i, line in enumerate(lines):
                        line_stripped = line.strip()
                        if (
                            line_stripped.endswith(":")
                            and not line.startswith(" ")
                            and not line.startswith("-")
                        ):
                            top_section = line_stripped[:-1]
                            context = top_section
                            sub_context = ""
                        elif line_stripped.endswith(":") and (
                            "volsync" in line_stripped.lower()
                            or "s3" in line_stripped.lower()
                            or "backup" in line_stripped.lower()
                            or "postgres" in line_stripped.lower()
                            or "cnpg" in line_stripped.lower()
                            or "postgres" in top_section.lower()
                            or "volsync" in top_section.lower()
                            or top_section == "s3-bucket"
                        ):
                            sub_context = line_stripped[:-1]
                            if top_section == "s3-bucket":
                                tier = sub_context.lower()
                                if tier in ("d", "d_cs01bb", "backblaze"):
                                    context = "s3-bucket (Tier D Backblaze)"
                                elif tier in ("a", "a_ps02sn", "synology"):
                                    context = "s3-bucket (Tier A Synology)"
                                elif tier in ("b", "b_cl01tl"):
                                    context = "s3-bucket (Tier B Talos)"
                                elif tier in ("c", "c_ps10rp"):
                                    context = "s3-bucket (Tier C Pi)"
                                else:
                                    context = f"s3-bucket {sub_context}"
                            elif "postgres" in top_section.lower() or "cnpg" in top_section.lower():
                                context = f"{top_section} {sub_context}"
                            elif "volsync" in top_section.lower():
                                context = f"{top_section} {sub_context}"
                            else:
                                context = sub_context

                        m = re.search(r'schedule:\s*["\']?([^"\']+)["\']?', line)
                        if m:
                            cron_expr = m.group(1).strip()
                            if len(cron_expr.split()) >= 5:
                                parts = rel_path.split(os.sep)
                                func_name = get_function_name(rel_path, context)
                                target = parts[1] if len(parts) > 1 else ""
                                app = "unknown"
                                if "helm" in parts:
                                    idx = parts.index("helm")
                                    if idx + 1 < len(parts):
                                        app = parts[idx + 1]
                                elif parts[0] == "hosts" and len(parts) >= 3:
                                    app = parts[2]
                                schedules.append(
                                    {
                                        "cron": cron_expr,
                                        "function": func_name,
                                        "app": app,
                                        "target": target,
                                    }
                                )
    schedules.sort(key=lambda s: (s["target"], s["app"], s["function"], s["cron"]))
    return schedules


def is_daily(cron_expr):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end = now + timedelta(days=7)
    start_time = now - timedelta(seconds=1)

    try:
        if len(cron_expr.split()) == 6:
            c = croniter(cron_expr, start_time, second_at_beginning=True)
        else:
            c = croniter(cron_expr, start_time)

        unique_days = set()
        for _ in range(500):
            nxt = c.get_next(datetime)
            if nxt >= end:
                break
            unique_days.add(nxt.date())

        if len(unique_days) >= 7:
            return True
        return False
    except Exception:
        return False


def format_app_link(app_name, target=""):
    if not app_name or app_name == "unknown":
        return "System"
    if target:
        candidate = APPS_DOCS_DIR / target / f"{app_name}.md"
        if candidate.exists():
            rel = os.path.relpath(candidate, OUT_DIR)
            return f"[{app_name}]({rel})"
    for candidate in sorted(APPS_DOCS_DIR.rglob(f"{app_name}.md")):
        rel = os.path.relpath(candidate, OUT_DIR)
        return f"[{app_name}]({rel})"
    return app_name


def render_markdown_table(rows, indent="    "):
    if not rows:
        return f"{indent}*No tasks scheduled.*\n"
    lines = [
        f"{indent}| Time | Application | Job Type | Schedule |",
        f"{indent}|---|---|---|---|",
    ]
    for row in rows:
        t, app, func, cron = row[0], row[1], row[2], row[3]
        target = row[4] if len(row) > 4 else ""
        app_link = format_app_link(app, target)
        lines.append(f"{indent}| {t} | {app_link} | {func} | {cron} |")
    return "\n".join(lines) + "\n"


def generate_daily_table(daily_schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end = now + timedelta(days=1)
    start_time = now - timedelta(seconds=1)
    raw_rows = []

    for sched in daily_schedules:
        cron_expr = sched["cron"]
        app = sched["app"]
        func = sched["function"]
        target = sched.get("target", "")

        times = []
        try:
            if len(cron_expr.split()) == 6:
                c = croniter(cron_expr, start_time, second_at_beginning=True)
            else:
                c = croniter(cron_expr, start_time)

            for _ in range(100):
                nxt = c.get_next(datetime)
                if nxt >= end:
                    break
                times.append(nxt.strftime("%H:%M"))
        except Exception:
            pass

        if len(times) > 5:
            raw_rows.append(("High Frequency", app, func, f"`{cron_expr}`", target))
        else:
            for t in times:
                raw_rows.append((t, app, func, f"`{cron_expr}`", target))

    # Deduplicate entries
    unique_rows = sorted(
        list(set(raw_rows)),
        key=lambda r: (
            "25:00" if r[0] == "High Frequency" else r[0],
            r[1],
            r[2],
            r[4] if len(r) > 4 else "",
        ),
    )

    # Sub-lists by time block
    overnight = [r for r in unique_rows if r[0] < "07:00"]
    morning = [r for r in unique_rows if "07:00" <= r[0] < "12:00"]
    afternoon = [r for r in unique_rows if r[0] >= "12:00" and r[0] != "High Frequency"]
    high_freq = [r for r in unique_rows if r[0] == "High Frequency"]

    # Sub-lists by category
    volsync = [r for r in unique_rows if r[2] == "VolSync Backups"]
    postgres = [r for r in unique_rows if r[2] == "Postgres Backups"]
    system_tasks = [r for r in unique_rows if r[2] not in ("VolSync Backups", "Postgres Backups")]

    table_lines = [
        "---",
        "title: Daily Jobs",
        "description: Cron Jobs running each day",
        "icon: material/calendar-today",
        "---",
        "",
        '<h1 align="center">Daily Jobs</h1>',
        "",
        "*Summary of all automated tasks and backups scheduled to run daily across the cluster.*",
        "",
        '=== "Time Window"',
        "",
        "    ### Overnight (00:00 – 06:59)",
        render_markdown_table(overnight, indent="    "),
        "    ### Morning Backups (07:00 – 11:59)",
        render_markdown_table(morning, indent="    "),
        "    ### Afternoon & Evening (12:00 – 23:59)",
        render_markdown_table(afternoon, indent="    "),
    ]

    if high_freq:
        table_lines.extend(
            [
                "    ### ⚡ High Frequency",
                render_markdown_table(high_freq, indent="    "),
            ]
        )

    table_lines.extend(
        [
            '=== "VolSync Backups"',
            "",
            render_markdown_table(volsync, indent="    "),
            '=== "Postgres Backups"',
            "",
            render_markdown_table(postgres, indent="    "),
            '=== "System & App Tasks"',
            "",
            render_markdown_table(system_tasks, indent="    "),
        ]
    )

    return "\n".join(table_lines)


def generate_weekly_table(weekly_schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    days_to_add = 6 - now.weekday() + 7
    generic_start = now + timedelta(days=days_to_add)
    end_date = generic_start + timedelta(days=7)

    occurrences = defaultdict(list)

    for sched in weekly_schedules:
        cron_expr = sched["cron"]
        func = sched["function"]
        app = sched["app"]

        target = sched.get("target", "")

        try:
            if len(cron_expr.split()) == 6:
                c = croniter(
                    cron_expr,
                    generic_start - timedelta(seconds=1),
                    second_at_beginning=True,
                )
            else:
                c = croniter(cron_expr, generic_start - timedelta(seconds=1))

            for _ in range(50):
                nxt = c.get_next(datetime)
                if nxt >= end_date:
                    break
                day_name = nxt.strftime("%A")
                t = nxt.strftime("%H:%M")
                occurrences[day_name].append((t, app, func, f"`{cron_expr}`", target))
        except Exception:
            pass

    days_of_week = [
        "Sunday",
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
    ]

    table_lines = [
        "---",
        "title: Weekly Jobs",
        "description: Cron Jobs running each week",
        "icon: material/calendar-today",
        "---",
        "",
        '<h1 align="center">Weekly Jobs</h1>',
        "",
        "*Automated maintenance and backup tasks scheduled on specific days of the week.*",
        "",
    ]

    for day_name in days_of_week:
        events = sorted(
            list(set(occurrences[day_name])),
            key=lambda r: (r[0], r[1], r[2]),
        )
        table_lines.append(f'=== "{day_name}"')
        table_lines.append("")
        if events:
            table_lines.append(render_markdown_table(events, indent="    "))
        else:
            table_lines.append("    *No weekly recurring jobs scheduled for this day.*\n")

    return "\n".join(table_lines)


def generate_markdown(schedules):
    daily = []
    weekly = []

    for s in schedules:
        if is_daily(s["cron"]):
            daily.append(s)
        else:
            weekly.append(s)

    daily_md = generate_daily_table(daily)
    weekly_md = generate_weekly_table(weekly)

    return daily_md, weekly_md


def generate_ics(schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end_date = now + timedelta(days=14)
    start_time = now - timedelta(seconds=1)

    events = []

    for sched in schedules:
        cron_expr = sched["cron"]
        func = sched["function"]
        app = sched["app"]

        try:
            if len(cron_expr.split()) == 6:
                c = croniter(cron_expr, start_time, second_at_beginning=True)
            else:
                c = croniter(cron_expr, start_time)

            for _ in range(500):
                nxt = c.get_next(datetime)
                if nxt >= end_date:
                    break

                iso_time = nxt.strftime("%Y%m%dT%H%M%SZ")
                # Deterministic UUID based on app, function, cron, and start time
                event_uid = str(
                    uuid.uuid5(uuid.NAMESPACE_DNS, f"{app}.{func}.{cron_expr}.{iso_time}")
                )

                e = Event()
                e.name = f"[{app}] {func}"
                e.begin = nxt
                e.duration = timedelta(minutes=5)
                e.description = f"App: {app}\\nTask: {func}\\nCron: {cron_expr}"
                e.uid = f"{event_uid}@alexlebens.dev"
                events.append(e)
        except Exception:
            pass

    # Sort deterministically by start time, name, and UID
    events.sort(key=lambda x: (x.begin, x.name, x.uid))

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:ics.py - http://git.io/lLljaA",
    ]
    for e in events:
        lines.append(str(e.serialize()))
    lines.append("END:VCALENDAR")

    return "\r\n".join(lines) + "\r\n"


def generate_grafana_json(schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end_date = now + timedelta(days=7)
    start_time = now - timedelta(seconds=1)
    events = []

    for sched in schedules:
        cron_expr = sched["cron"]
        func = sched["function"]
        app = sched["app"]

        try:
            if len(cron_expr.split()) == 6:
                c = croniter(cron_expr, start_time, second_at_beginning=True)
            else:
                c = croniter(cron_expr, start_time)

            for _ in range(500):
                nxt = c.get_next(datetime)
                if nxt >= end_date:
                    break

                # Make timezone aware (local, assuming UTC here for grafana simplification)
                # We will output as ISO 8601 with Z
                iso_time = nxt.strftime("%Y-%m-%dT%H:%M:%SZ")

                events.append(
                    {
                        "timestamp": iso_time,
                        "app": app,
                        "function": func,
                        "cron": cron_expr,
                    }
                )
        except Exception:
            pass

    # Sort deterministically by timestamp, app, and function
    events.sort(key=lambda ev: (ev["timestamp"], ev["app"], ev["function"]))

    return json.dumps(events, indent=2) + "\n"


def update_app_docs(schedules):
    if not APPS_DOCS_DIR.exists():
        return

    app_schedules = defaultdict(list)
    target_app_schedules = defaultdict(list)
    for item in schedules:
        app_name = item.get("app")
        target_name = item.get("target", "")
        if app_name and app_name != "unknown":
            app_schedules[app_name].append(item)
            if target_name:
                target_app_schedules[(target_name, app_name)].append(item)

    updated_count = 0
    for md_file in sorted(APPS_DOCS_DIR.rglob("*.md")):
        if md_file.stem == "index":
            continue

        app_name = md_file.stem
        target_name = md_file.parent.name
        items = target_app_schedules.get((target_name, app_name), [])
        if not items and not any(k[1] == app_name for k in target_app_schedules):
            items = app_schedules.get(app_name, [])

        daily_rel = os.path.relpath(OUT_DIR / "daily.md", md_file.parent)
        weekly_rel = os.path.relpath(OUT_DIR / "weekly.md", md_file.parent)

        lines = ["## Schedules & Backups", ""]
        if items:
            seen = set()
            unique_items = []
            for it in items:
                key = (it["function"], it["cron"])
                if key not in seen:
                    seen.add(key)
                    unique_items.append(it)

            lines.append("| Job Type | Schedule |")
            lines.append("|---|---|")
            for it in unique_items:
                lines.append(f"| {it['function']} | `{it['cron']}` |")
            lines.append("")
        else:
            lines.append("*No automated backup schedules configured for this application.*")
            lines.append("")

        lines.append(
            f"*View all homelab schedules on the [Daily Schedules]({daily_rel}) and [Weekly Schedules]({weekly_rel}) pages.*"
        )
        section_content = "\n".join(lines)

        content = md_file.read_text()
        pattern = re.compile(
            r"\n*## Schedules & Backups.*?(?=\n## Guides|\n## Sources|\Z)", re.DOTALL
        )
        if pattern.search(content):
            content = pattern.sub(f"\n\n{section_content}", content)
        elif "## Guides" in content:
            content = content.replace("## Guides", f"{section_content}\n\n## Guides", 1)
        elif "## Sources" in content:
            content = content.replace("## Sources", f"{section_content}\n\n## Sources", 1)
        else:
            content = content.rstrip() + f"\n\n{section_content}\n"

        md_file.write_text(content.rstrip() + "\n")
        updated_count += 1

    print(f"Updated schedules across {updated_count} application docs.")


if __name__ == "__main__":
    schedules = find_schedules()
    update_app_docs(schedules)

    daily_md, weekly_md = generate_markdown(schedules)
    ics_out = generate_ics(schedules)
    json_out = generate_grafana_json(schedules)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(OUT_DIR / "daily.md", "w") as f:
        f.write(daily_md)

    with open(OUT_DIR / "weekly.md", "w") as f:
        f.write(weekly_md)

    with open(OUT_DIR / "schedules.ics", "w") as f:
        f.write(ics_out)

    with open(OUT_DIR / "schedules.json", "w") as f:
        f.write(json_out)

    print(f"Generated schedules at {OUT_DIR} (daily.md, weekly.md, schedules.ics, schedules.json)")

    try:
        import subprocess

        subprocess.run(
            [
                "npx",
                "--yes",
                "prettier",
                "--write",
                str(OUT_DIR / "daily.md"),
                str(OUT_DIR / "weekly.md"),
                str(APPS_DOCS_DIR),
            ],
            check=True,
        )
        print("Successfully formatted markdown files with Prettier.")
    except Exception as e:
        print(f"Could not run Prettier: {e}")
