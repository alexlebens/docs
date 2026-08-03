# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
#     "croniter",
#     "ics",
# ]
# ///

import os
import re
import json
from datetime import datetime, timedelta, timezone
from collections import defaultdict
from pathlib import Path

try:
    from croniter import croniter
except ImportError:
    print("Please install croniter: pip install croniter")
    exit(1)

try:
    from ics import Calendar, Event
except ImportError:
    print("Please install ics: pip install ics")
    exit(1)


INFRA_DIR = Path(os.environ.get("INFRA_DIR", "../infrastructure"))
DOCS_DIR = Path(os.environ.get("DOCS_DIR", "."))
OUT_DIR = DOCS_DIR / "docs" / "Infrastructure"


def get_function_name(file_path, context):
    path_lower = file_path.lower()
    context_lower = context.lower()

    if (
        "postgres" in path_lower
        or "cloudnative-pg" in path_lower
        or "postgres" in context_lower
    ):
        return "Postgres Backups"
    elif "volsync" in path_lower or "volsync" in context_lower:
        return "VolSync Backups"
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
                    for i, line in enumerate(lines):
                        line_stripped = line.strip()
                        if (
                            line_stripped.endswith(":")
                            and not line.startswith(" ")
                            and not line.startswith("-")
                        ):
                            context = line_stripped[:-1]
                        elif (
                            line_stripped.endswith(":")
                            and "volsync" in line_stripped.lower()
                        ):
                            context = line_stripped[:-1]

                        m = re.search(r'schedule:\s*["\']?([^"\']+)["\']?', line)
                        if m:
                            cron_expr = m.group(1).strip()
                            if len(cron_expr.split()) >= 5:
                                func_name = get_function_name(rel_path, context)
                                app = "unknown"
                                parts = rel_path.split(os.sep)
                                if "helm" in parts:
                                    idx = parts.index("helm")
                                    if idx + 1 < len(parts):
                                        app = parts[idx + 1]
                                schedules.append(
                                    {
                                        "cron": cron_expr,
                                        "function": func_name,
                                        "app": app,
                                    }
                                )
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
    except:
        return False


def generate_daily_table(daily_schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end = now + timedelta(days=1)
    start_time = now - timedelta(seconds=1)
    rows = []

    for sched in daily_schedules:
        cron_expr = sched["cron"]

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
        except:
            pass

        if len(times) > 5:
            rows.append(
                ("High Frequency", sched["app"], sched["function"], f"`{cron_expr}`")
            )
        else:
            for t in times:
                rows.append((t, sched["app"], sched["function"], f"`{cron_expr}`"))

    def sort_key(row):
        t = row[0]
        if t == "High Frequency":
            return ("25:00", row[1], row[2])
        return (t, row[1], row[2])

    rows.sort(key=sort_key)

    table_lines = []
    table_lines.append("---")
    table_lines.append("title: Daily Jobs")
    table_lines.append("description: Cron Jobs running each day")
    table_lines.append("icon: material/calendar-today")
    table_lines.append("---")
    table_lines.append("")
    table_lines.append('<h1 align="center">Daily Jobs</h1>')
    table_lines.append("")
    table_lines.append('<figure markdown="span">')
    table_lines.append(
        '  ![Daily Jobs](../images/server.png){ width="300" loading=lazy .no-image-shadow }'
    )
    table_lines.append("  <figcaption>Cron Jobs running each day.</figcaption>")
    table_lines.append("</figure>")
    table_lines.append("")
    table_lines.append("</br>")
    table_lines.append("")
    table_lines.append("| Time | Application | Job Type | Cron Expression |")
    table_lines.append("|---|---|---|---|")
    for row in rows:
        table_lines.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} |")

    return "\n".join(table_lines)


def generate_weekly_table(weekly_schedules):
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    days_to_add = 6 - now.weekday() + 7
    generic_start = now + timedelta(days=days_to_add)
    end_date = generic_start + timedelta(days=7)

    occurrences = defaultdict(lambda: defaultdict(list))
    all_functions = set()

    for sched in weekly_schedules:
        cron_expr = sched["cron"]
        func = sched["function"]
        app = sched["app"]
        all_functions.add(func)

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
                occurrences[day_name][func].append(f"{t} ({app})")
        except Exception as e:
            pass

    functions = sorted(list(all_functions))
    if "Postgres Backups" in functions:
        functions.remove("Postgres Backups")
        functions.insert(0, "Postgres Backups")
    if "VolSync Backups" in functions:
        functions.remove("VolSync Backups")
        (
            functions.insert(1, "VolSync Backups")
            if len(functions) > 1
            else functions.append("VolSync Backups")
        )

    table_lines = []
    table_lines.append("---")
    table_lines.append("title: Weekly Jobs")
    table_lines.append("description: Cron Jobs running each week")
    table_lines.append("icon: material/calendar-today")
    table_lines.append("---")
    table_lines.append("")
    table_lines.append('<h1 align="center">Weekly Jobs</h1>')
    table_lines.append("")
    table_lines.append('<figure markdown="span">')
    table_lines.append(
        '  ![Weekly Jobs](../images/server.png){ width="300" loading=lazy .no-image-shadow }'
    )
    table_lines.append("  <figcaption>Cron Jobs running each week.</figcaption>")
    table_lines.append("</figure>")
    table_lines.append("")
    table_lines.append("</br>")
    table_lines.append("")
    header = ["Day"] + functions
    table_lines.append("| " + " | ".join(header) + " |")
    table_lines.append("| " + " | ".join(["---"] * len(header)) + " |")

    days_of_week = [
        "Sunday",
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
    ]

    for day_name in days_of_week:
        row = [day_name]
        for func in functions:
            events = occurrences[day_name].get(func, [])
            if events:
                events = sorted(list(set(events)))
                row.append("<br>".join(events))
            else:
                row.append("-")
        table_lines.append("| " + " | ".join(row) + " |")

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
    cal = Calendar()
    now = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end_date = now + timedelta(days=14)
    start_time = now - timedelta(seconds=1)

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

                e = Event()
                e.name = f"[{app}] {func}"
                e.begin = nxt
                e.duration = timedelta(minutes=5)
                e.description = f"App: {app}\\nTask: {func}\\nCron: {cron_expr}"
                cal.events.add(e)
        except Exception as e:
            pass

    return str(cal)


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
        except:
            pass

    return json.dumps(events, indent=2)


if __name__ == "__main__":
    schedules = find_schedules()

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

    print(
        f"Generated schedules at {OUT_DIR} (daily.md, weekly.md, schedules.ics, schedules.json)"
    )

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
            ],
            check=True,
        )
        print("Successfully formatted markdown files with Prettier.")
    except Exception as e:
        print(f"Could not run Prettier: {e}")
