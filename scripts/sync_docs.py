# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
#     "zensical",
# ]
# ///

import os
import re
import subprocess
import sys
import tomllib
import urllib.parse
from pathlib import Path

import yaml
import zensical

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

try:
    from extract_resources import extract_app_resources, format_resources_markdown
except ImportError:
    try:
        from scripts.extract_resources import (
            extract_app_resources,
            format_resources_markdown,
        )
    except ImportError:
        extract_app_resources = None
        format_resources_markdown = None

DOCS_DIR = Path(os.environ.get("DOCS_DIR", SCRIPT_DIR.parent)).resolve()
INFRA_DIR = Path(os.environ.get("INFRA_DIR", DOCS_DIR.parent / "infrastructure")).resolve()
CLUSTER = os.environ.get("CLUSTER", "cl01tl")
HELM_DIR = INFRA_DIR / "clusters" / CLUSTER / "helm"
APPS_DOCS_DIR = DOCS_DIR / "docs" / "Applications" / CLUSTER
MANIFESTS_DIR = Path(
    os.environ.get("MANIFESTS_DIR", DOCS_DIR.parent / "infrastructure-manifests")
).resolve()
CLUSTERS_MANIFESTS = MANIFESTS_DIR / "clusters" / CLUSTER / "manifests"


def is_internal_url(url: str) -> bool:
    low = url.lower()
    return (
        "gitea-http.gitea" in low
        or ".svc.cluster.local" in low
        or ":3000" in low
        or "127.0.0.1" in low
        or "localhost" in low
    )


def get_gitea_url() -> str:
    for env_var in ["GITEA_PUBLIC_URL", "GITEA_URL", "GITEA_SERVER_URL", "GITHUB_SERVER_URL"]:
        val = os.environ.get(env_var)
        if val and not is_internal_url(val):
            return val.rstrip("/")

    host = os.environ.get("GITEA_HOST") or os.environ.get("GIT_HOST")
    if host and not is_internal_url(host):
        return host if host.startswith("http") else f"https://{host.strip('/')}"

    zensical_file = DOCS_DIR / "zensical.toml"
    if zensical_file.exists():
        try:
            with open(zensical_file, "rb") as f:
                config = tomllib.load(f)
                repo_url = config.get("project", {}).get("repo_url")
                if repo_url and not is_internal_url(repo_url):
                    parsed = urllib.parse.urlparse(repo_url)
                    return f"{parsed.scheme}://{parsed.netloc}"
        except Exception:
            pass

    return "https://gitea.alexlebens.dev"


def parse_yaml(file_path):
    if not file_path.exists():
        return {}
    with open(file_path, "r") as f:
        try:
            return yaml.safe_load(f) or {}
        except Exception:
            return {}


def extract_info(app_name, app_dir):
    chart_yaml = app_dir / "Chart.yaml"
    values_yaml = app_dir / "values.yaml"

    chart_data = parse_yaml(chart_yaml)
    values_data = parse_yaml(values_yaml)

    gitea_url = get_gitea_url()
    owner = os.environ.get("REPO_OWNER", "alexlebens")
    infra_repo = os.environ.get("INFRA_REPO", "infrastructure")
    branch = os.environ.get("INFRA_BRANCH", "main")
    chart_link = (
        f"{gitea_url}/{owner}/{infra_repo}/src/branch/{branch}/clusters/{CLUSTER}/helm/{app_name}"
    )

    info = {
        "appVersion": chart_data.get("appVersion", "Unknown"),
        "sources": chart_data.get("sources", []),
        "chart_link": chart_link,
        "endpoints": [],
    }

    def find_endpoints(data):
        endpoints = []
        if isinstance(data, dict):
            for k, v in data.items():
                if k in ("appUrl", "targetUrl") and isinstance(v, str) and "." in v:
                    endpoints.append(v)
                elif k == "hostnames" and isinstance(v, list):
                    for item in v:
                        if isinstance(item, str) and "." in item:
                            endpoints.append(item)
                elif k == "hosts" and isinstance(v, list):
                    for item in v:
                        if isinstance(item, str) and "." in item:
                            endpoints.append(item)
                        elif isinstance(item, dict) and "host" in item:
                            if isinstance(item["host"], str) and "." in item["host"]:
                                endpoints.append(item["host"])
                else:
                    endpoints.extend(find_endpoints(v))
        elif isinstance(data, list):
            for item in data:
                endpoints.extend(find_endpoints(item))
        return endpoints

    info["endpoints"] = list(set(find_endpoints(values_data)))

    return info


def archive_orphaned_docs():
    if not HELM_DIR.exists() or not APPS_DOCS_DIR.exists():
        return

    active_apps = {d.name for d in HELM_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")}
    archive_dir = DOCS_DIR / "archive" / "Applications" / CLUSTER

    for md_file in APPS_DOCS_DIR.iterdir():
        if md_file.is_file() and md_file.suffix == ".md" and md_file.stem != "index":
            if md_file.stem not in active_apps:
                archive_dir.mkdir(parents=True, exist_ok=True)
                target_file = archive_dir / md_file.name
                md_file.rename(target_file)
                print(f"Archived orphaned doc: {md_file.name} to {archive_dir.name}/")


def update_docs():
    if not HELM_DIR.exists():
        print(f"Error: Helm directory {HELM_DIR} not found.")
        return

    for app_dir in HELM_DIR.iterdir():
        if not app_dir.is_dir() or app_dir.name.startswith("."):
            continue
        app_name = app_dir.name

        info = extract_info(app_name, app_dir)

        md_file = APPS_DOCS_DIR / f"{app_name}.md"

        if not md_file.exists():
            template_file = DOCS_DIR / "scripts" / "_template.md"
            if template_file.exists():
                app_title = app_name.replace("-", " ").title()

                app_icon = "material/application"
                try:
                    zensical_path = Path(zensical.__file__).parent
                    icon_path = (
                        zensical_path / "templates" / ".icons" / "simple" / f"{app_name}.svg"
                    )
                    if icon_path.exists():
                        app_icon = f"simple/{app_name}"
                except Exception:
                    pass

                content = template_file.read_text()
                content = content.replace("{{APP_NAME_TITLE}}", app_title)
                content = content.replace("{{APP_NAME}}", app_name)
                content = content.replace("{{APP_ICON}}", app_icon)
                md_file.write_text(content)
                print(f"Created new doc {md_file.name} from template")
            else:
                continue

        target_file = md_file

        print(f"Updating {target_file.name}...")

        with open(target_file, "r") as f:
            content = f.read()

        lines = []
        lines.append("## Sources")
        lines.append("")
        lines.append(f"- **Version:** `{info['appVersion']}`")
        lines.append(f"- **Chart Source:** [Link]({info['chart_link']})")

        if info["sources"]:
            lines.append("- **App Sources:**")
            for s in info["sources"]:
                visible_text = re.sub(r"^https?://", "", s)
                lines.append(f"    - [{visible_text}]({s})")

        homelab_dir = DOCS_DIR / "docs" / "Guides"
        app_words = [w for w in app_name.lower().replace("-", " ").split() if w]

        if homelab_dir.exists():
            target_folder = None
            folders = [
                f for f in homelab_dir.iterdir() if f.is_dir() and not f.name.startswith(".")
            ]
            folders.sort(key=lambda x: len(x.name), reverse=True)
            for folder in folders:
                folder_words = [w for w in folder.name.lower().replace("-", " ").split() if w]

                if not app_words or not folder_words:
                    continue

                min_len = min(len(app_words), len(folder_words))
                if app_words[:min_len] == folder_words[:min_len]:
                    target_folder = folder
                    break

            if target_folder:
                homelab_docs = []
                for md_file in sorted(target_folder.rglob("*.md")):
                    if md_file.name == "index.md":
                        continue

                    title = md_file.stem.replace("-", " ").title()
                    try:
                        content_head = md_file.read_text()[:1000]
                        match = re.search(
                            r"^title:\s*['\"]?(.+?)['\"]?$", content_head, re.MULTILINE
                        )
                        if match:
                            title = match.group(1).strip()
                    except Exception:
                        pass

                    rel_path_str = os.path.relpath(md_file, APPS_DOCS_DIR)
                    homelab_docs.append(f"- [{title}]({rel_path_str})")

                if homelab_docs:
                    guides_lines = ["## Guides", ""]
                    guides_lines.extend(homelab_docs)
                    guides_lines.append("")
                    lines = guides_lines + lines

        generated_block = "\n".join(lines)

        content = re.sub(r"\n*## Guides.*?(?=\n#|\Z)", "", content, flags=re.DOTALL)

        pattern = re.compile(r"## Sources.*?(?=\n#|\Z)", re.DOTALL)
        replacement = generated_block

        if pattern.search(content):
            content = pattern.sub(replacement, content)
        else:
            content += f"\n\n{replacement}\n"

        if extract_app_resources and format_resources_markdown and CLUSTERS_MANIFESTS.exists():
            res_info = extract_app_resources(app_name, CLUSTERS_MANIFESTS)
            if res_info:
                res_block = format_resources_markdown(res_info)
                if res_block:
                    res_pattern = re.compile(
                        r"\n*## Deployed Resources.*?(?=\n## Schedules & Backups|\n## Sources|\Z)",
                        re.DOTALL,
                    )
                    if res_pattern.search(content):
                        content = res_pattern.sub(f"\n\n{res_block}", content)
                    elif "## Schedules & Backups" in content:
                        content = content.replace(
                            "## Schedules & Backups",
                            f"{res_block}\n\n## Schedules & Backups",
                            1,
                        )
                    elif "## Sources" in content:
                        content = content.replace("## Sources", f"{res_block}\n\n## Sources", 1)
                    else:
                        content = content.rstrip() + f"\n\n{res_block}\n"

        endpoints_html = []
        seen_urls = set()
        if info["endpoints"]:
            for i, e in enumerate(sorted(info["endpoints"])):
                url = e if e.startswith("http") else f"https://{e}"
                if url in seen_urls:
                    continue
                seen_urls.add(url)

                parsed_host = urllib.parse.urlparse(url).netloc or e
                hostname = parsed_host.split(".")[0]
                label = hostname.replace("-", " ").title()

                endpoints_html.append(
                    f'  <a href="{url}" class="md-button md-button--app">{label}</a>'
                )

        endpoints_block = "\n".join(endpoints_html)

        strip_pattern = r'\n?\s*<a href="[^"]*" class="md-button md-button--(?:primary">Open App.*?|app">.*?)</a>'
        content = re.sub(strip_pattern, "", content)

        if endpoints_block:
            if '<div align="center">' in content:
                content = re.sub(
                    r'(<div align="center">.*?)(</div>)',
                    lambda m: f"{m.group(1).rstrip()}\n{endpoints_block}\n{m.group(2)}",
                    content,
                    count=1,
                    flags=re.DOTALL,
                )
            elif "</figure>" in content:
                div_block = f'<div align="center">\n{endpoints_block}\n</div>'
                content = content.replace("</figure>", f"</figure>\n\n{div_block}", 1)
            else:
                content = re.sub(
                    r"(<h1.*?>.*?</h1>)",
                    lambda m: f'{m.group(1)}\n\n<div align="center">\n{endpoints_block}\n</div>',
                    content,
                    count=1,
                    flags=re.DOTALL,
                )

        content = re.sub(
            r'(<a[^>]+class="md-button md-button--)primary("[^>]*>.*?Grafana.*?</a>)',
            r"\g<1>grafana\g<2>",
            content,
            flags=re.IGNORECASE,
        )

        content = content.rstrip() + "\n"
        with open(target_file, "w") as f:
            f.write(content)

    archive_orphaned_docs()

    print("\nRunning prettier on updated files...")
    try:
        subprocess.run(["npx", "--yes", "prettier", "--write", str(APPS_DOCS_DIR)], check=True)
    except Exception as e:
        print(f"Failed to run prettier: {e}")


if __name__ == "__main__":
    update_docs()
