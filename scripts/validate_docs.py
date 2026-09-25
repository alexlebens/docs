# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
# ]
# ///

import os
import sys
import re
import yaml
import tomllib
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DOCS_DIR = Path(os.environ.get("DOCS_DIR", SCRIPT_DIR.parent)).resolve()
INFRA_DIR = Path(
    os.environ.get("INFRA_DIR", DOCS_DIR.parent / "infrastructure")
).resolve()
CLUSTER = os.environ.get("CLUSTER", "cl01tl")
HELM_DIR = INFRA_DIR / "clusters" / CLUSTER / "helm"
APPS_DOCS_DIR = DOCS_DIR / "docs" / "Applications" / CLUSTER


def get_base_url() -> str:
    env_url = os.environ.get("DOCS_URL") or os.environ.get("SITE_URL")
    if env_url:
        return env_url.rstrip("/")

    zensical_file = DOCS_DIR / "zensical.toml"
    if zensical_file.exists():
        try:
            with open(zensical_file, "rb") as f:
                config = tomllib.load(f)
                url = config.get("project", {}).get("site_url")
                if url:
                    return url.rstrip("/")
        except Exception:
            pass

    return "https://docs.alexlebens.dev"


def validate_docs():
    errors = []
    warnings = []

    if not HELM_DIR.exists():
        errors.append(f"Helm directory not found: {HELM_DIR}")
        report_and_exit(errors, warnings)

    if not APPS_DOCS_DIR.exists():
        errors.append(f"Applications docs directory not found: {APPS_DOCS_DIR}")
        report_and_exit(errors, warnings)

    helm_apps = sorted(
        [
            d.name
            for d in HELM_DIR.iterdir()
            if d.is_dir() and not d.name.startswith(".")
        ]
    )
    doc_files = {
        f.stem
        for f in APPS_DOCS_DIR.iterdir()
        if f.is_file() and f.suffix == ".md" and f.stem != "index"
    }

    print(
        f"Auditing {len(helm_apps)} Helm applications and {len(doc_files)} documentation pages...\n"
    )

    base_url = get_base_url()

    for app in helm_apps:
        chart_file = HELM_DIR / app / "Chart.yaml"
        doc_file = APPS_DOCS_DIR / f"{app}.md"

        # Check doc parity
        if app not in doc_files:
            errors.append(
                f"[{app}] Missing documentation file: docs/docs/Applications/{CLUSTER}/{app}.md"
            )

        # Check Chart.yaml home link
        if chart_file.exists():
            try:
                with open(chart_file, "r") as f:
                    chart_data = yaml.safe_load(f) or {}

                home_url = chart_data.get("home", "")
                expected_home = f"{base_url}/Applications/{CLUSTER}/{app}/"

                if not home_url:
                    warnings.append(
                        f"[{app}] Missing 'home' field in Chart.yaml (expected: {expected_home})"
                    )
                elif home_url.rstrip("/") != expected_home.rstrip("/"):
                    errors.append(
                        f"[{app}] Broken/Mismatched 'home' URL in Chart.yaml: '{home_url}' (expected: '{expected_home}')"
                    )
            except Exception as e:
                errors.append(f"[{app}] Failed to parse Chart.yaml: {e}")
        else:
            errors.append(f"[{app}] Missing Chart.yaml in {chart_file}")

    # Check for orphaned docs
    for doc in sorted(doc_files):
        if doc not in helm_apps:
            warnings.append(
                f"[{doc}] Orphaned documentation file (no matching Helm chart in {HELM_DIR})"
            )

    # Check relative application links inside existing docs
    app_link_pattern = re.compile(r"\[([^\]]+)\]\(\./([^/\)]+)/?\)")
    for doc_file_path in sorted(APPS_DOCS_DIR.glob("*.md")):
        if doc_file_path.stem == "index":
            continue
        try:
            content = doc_file_path.read_text()
            for match in app_link_pattern.finditer(content):
                raw_target = match.group(2)
                target_app = raw_target.split("#")[0].split("?")[0].rstrip("/")
                if target_app.endswith(".md"):
                    target_app = target_app[:-3]
                if target_app and target_app not in doc_files:
                    errors.append(
                        f"[{doc_file_path.name}] Broken relative app link: './{raw_target}' target doc does not exist"
                    )
        except Exception as e:
            warnings.append(
                f"[{doc_file_path.name}] Could not read doc for link validation: {e}"
            )

    report_and_exit(errors, warnings)


def report_and_exit(errors, warnings):
    if warnings:
        print("=== WARNINGS ===")
        for w in warnings:
            print(f"  {w}")
        print()

    if errors:
        print("=== ERRORS ===")
        for err in errors:
            print(f"  {err}")
        print()

        print(f"Validation FAILED: {len(errors)} error(s) found.")
        sys.exit(1)

    print("All applications and documentation links passed validation successfully!")
    sys.exit(0)


if __name__ == "__main__":
    validate_docs()
