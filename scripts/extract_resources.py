# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
# ]
# ///

import os
import re
import yaml
from pathlib import Path
from collections import defaultdict

SCRIPT_DIR = Path(__file__).resolve().parent
DOCS_DIR = Path(os.environ.get("DOCS_DIR", SCRIPT_DIR.parent)).resolve()
MANIFESTS_DIR = Path(
    os.environ.get("MANIFESTS_DIR", DOCS_DIR.parent / "infrastructure-manifests")
).resolve()
CLUSTERS_MANIFESTS = MANIFESTS_DIR / "clusters" / "cl01tl" / "manifests"


def parse_cpu(cpu_str):
    if not cpu_str:
        return 0.0
    cpu_str = str(cpu_str).strip()
    if cpu_str.endswith("m"):
        return float(cpu_str[:-1]) / 1000.0
    elif cpu_str.endswith("u"):
        return float(cpu_str[:-1]) / 1000000.0
    try:
        return float(cpu_str)
    except ValueError:
        return 0.0


def parse_memory_bytes(mem_str):
    if not mem_str:
        return 0
    mem_str = str(mem_str).strip()
    units = {
        "Ki": 1024,
        "Mi": 1024**2,
        "Gi": 1024**3,
        "Ti": 1024**4,
        "K": 1000,
        "M": 1000**2,
        "G": 1000**3,
        "T": 1000**4,
    }
    for unit, multiplier in units.items():
        if mem_str.endswith(unit):
            try:
                return int(float(mem_str[: -len(unit)]) * multiplier)
            except ValueError:
                return 0
    try:
        return int(mem_str)
    except ValueError:
        return 0


def format_memory(bytes_val):
    if bytes_val <= 0:
        return "0Mi"
    if bytes_val >= 1024**3 and bytes_val % (1024**3) == 0:
        return f"{bytes_val // (1024**3)}Gi"
    elif bytes_val >= 1024**3:
        return f"{bytes_val / (1024**3):.1f}Gi"
    else:
        return f"{int(bytes_val / (1024**2))}Mi"


def format_cpu(cores):
    if cores <= 0.0:
        return "0m"
    if cores < 1.0:
        return f"{int(cores * 1000)}m"
    return f"{cores:.1f} cores" if cores % 1 != 0 else f"{int(cores)} cores"


def extract_app_resources(app_name, manifests_dir=None):
    if manifests_dir is None:
        manifests_dir = CLUSTERS_MANIFESTS
    app_dir = manifests_dir / app_name
    if not app_dir.exists() or not app_dir.is_dir():
        return None

    info = {
        "workloads": [],
        "total_cpu_req": 0.0,
        "total_mem_req": 0,
        "gpus": [],
        "pvcs": [],
        "storage_classes": defaultdict(int),
        "total_storage_bytes": 0,
        "http_routes": [],
        "gateways": set(),
        "has_cloudflared": False,
        "has_gluetun": False,
        "gluetun_vpn": None,
        "has_pocket_id": False,
        "has_oauth2_proxy": False,
        "has_valkey": False,
        "cnpg_clusters": [],
        "has_probe": False,
        "has_servicemonitor": False,
        "has_dashboard": False,
    }

    yaml_files = sorted(app_dir.glob("*.yaml"))

    for fpath in yaml_files:
        try:
            with open(fpath, "r") as f:
                docs = list(yaml.safe_load_all(f))
        except Exception:
            continue

        for doc in docs:
            if not isinstance(doc, dict):
                continue

            kind = doc.get("kind", "")
            metadata = doc.get("metadata", {})
            name = metadata.get("name", "")
            spec = doc.get("spec", {})

            # Observability
            if kind == "Probe":
                info["has_probe"] = True
            elif kind == "ServiceMonitor" or kind == "PodMonitor":
                info["has_servicemonitor"] = True
            elif kind == "GrafanaDashboard":
                info["has_dashboard"] = True

            # Auth
            elif kind == "PocketIDOIDCClient":
                info["has_pocket_id"] = True

            # CNPG Database
            elif kind == "Cluster" and "postgresql" in doc.get("apiVersion", ""):
                info["cnpg_clusters"].append(name)

            # HTTPRoute
            elif kind == "HTTPRoute":
                hostnames = spec.get("hostnames", [])
                info["http_routes"].extend(hostnames)
                for pref in spec.get("parentRefs", []):
                    if isinstance(pref, dict) and pref.get("name"):
                        info["gateways"].add(pref["name"])

            # PersistentVolumeClaim
            elif kind == "PersistentVolumeClaim":
                sc = spec.get("storageClassName", "default")
                req_storage = (
                    spec.get("resources", {}).get("requests", {}).get("storage", "")
                )
                bytes_val = parse_memory_bytes(req_storage)
                info["pvcs"].append(
                    {
                        "name": name,
                        "storageClass": sc,
                        "storage": req_storage,
                        "bytes": bytes_val,
                    }
                )
                info["storage_classes"][sc] += bytes_val
                info["total_storage_bytes"] += bytes_val

            # Workloads (Deployment, StatefulSet, DaemonSet)
            elif kind in ("Deployment", "StatefulSet", "DaemonSet"):
                info["workloads"].append(f"{kind}/{name}")

                if "valkey" in name.lower() or "redis" in name.lower():
                    info["has_valkey"] = True

                # Check StatefulSet volumeClaimTemplates
                if kind == "StatefulSet":
                    for vct in spec.get("volumeClaimTemplates") or []:
                        vct_spec = vct.get("spec") or {}
                        sc = vct_spec.get("storageClassName", "default")
                        req_storage = (
                            (vct_spec.get("resources") or {}).get("requests") or {}
                        ).get("storage", "")
                        bytes_val = parse_memory_bytes(req_storage)
                        vct_name = (vct.get("metadata") or {}).get("name", name)
                        info["pvcs"].append(
                            {
                                "name": vct_name,
                                "storageClass": sc,
                                "storage": req_storage,
                                "bytes": bytes_val,
                            }
                        )
                        info["storage_classes"][sc] += bytes_val
                        info["total_storage_bytes"] += bytes_val

                # Container inspections
                template_spec = (spec.get("template") or {}).get("spec") or {}
                containers = template_spec.get("containers") or []
                init_containers = template_spec.get("initContainers") or []

                for c in containers + init_containers:
                    if not isinstance(c, dict):
                        continue
                    c_name = c.get("name", "")
                    c_image = c.get("image", "")

                    if (
                        "cloudflared" in c_name.lower()
                        or "cloudflared" in c_image.lower()
                    ):
                        info["has_cloudflared"] = True
                    if (
                        "oauth2-proxy" in c_name.lower()
                        or "oauth2-proxy" in c_image.lower()
                    ):
                        info["has_oauth2_proxy"] = True
                    if "gluetun" in c_name.lower() or "gluetun" in c_image.lower():
                        info["has_gluetun"] = True
                        for env_var in c.get("env") or []:
                            if (
                                isinstance(env_var, dict)
                                and env_var.get("name") == "VPN_SERVICE_PROVIDER"
                            ):
                                info["gluetun_vpn"] = env_var.get("value")

                    resources = c.get("resources") or {}
                    requests = resources.get("requests") or {}

                    if requests.get("cpu"):
                        info["total_cpu_req"] += parse_cpu(requests["cpu"])
                    if requests.get("memory"):
                        info["total_mem_req"] += parse_memory_bytes(requests["memory"])

                    # Check GPUs
                    for k, v in requests.items():
                        if "gpu" in str(k).lower():
                            gpu_name = str(k).replace("gpu.", "").replace(".com", "")
                            info["gpus"].append(f"{gpu_name}: {v}")

    # Remove duplicates
    info["http_routes"] = sorted(list(set(info["http_routes"])))
    info["gateways"] = sorted(list(info["gateways"]))
    info["gpus"] = sorted(list(set(info["gpus"])))
    info["cnpg_clusters"] = sorted(list(set(info["cnpg_clusters"])))

    return info


def format_resources_markdown(info):
    if not info:
        return ""

    rows = []

    # Compute
    cpu_str = format_cpu(info["total_cpu_req"])
    mem_str = format_memory(info["total_mem_req"])
    if info["total_cpu_req"] > 0 or info["total_mem_req"] > 0:
        rows.append(
            f"| **Compute (Requests)** | `{cpu_str}` CPU / `{mem_str}` Memory |"
        )

    # Hardware / Acceleration
    if info["gpus"]:
        rows.append(f"| **GPU / Acceleration** | {', '.join(info['gpus'])} |")

    # Storage
    if info["pvcs"]:
        sc_summaries = []
        for sc, bval in sorted(info["storage_classes"].items()):
            sc_summaries.append(f"`{format_memory(bval)}` ({sc})")
        total_str = format_memory(info["total_storage_bytes"])
        storage_summary = f"{total_str} Total &mdash; " + ", ".join(sc_summaries)
        rows.append(f"| **Storage Requested** | {storage_summary} |")

    # Ingress & Connectivity
    net_items = []
    if info["http_routes"]:
        gateway_lbl = f" via {info['gateways'][0]}" if info["gateways"] else ""
        net_items.append(f"HTTPRoute{gateway_lbl} (`{', '.join(info['http_routes'])}`)")
    if info["has_cloudflared"]:
        net_items.append("Cloudflare Tunnel (`cloudflared`)")
    if info["has_gluetun"]:
        vpn_lbl = f" ({info['gluetun_vpn'].title()})" if info["gluetun_vpn"] else ""
        net_items.append(f"Gluetun VPN{vpn_lbl}")
    if net_items:
        rows.append(f"| **Connectivity** | {', '.join(net_items)} |")

    # Database & Cache
    data_items = []
    if info["cnpg_clusters"]:
        data_items.append("CloudNativePG (PostgreSQL)")
    if info["has_valkey"]:
        data_items.append("Valkey Cache")
    if data_items:
        rows.append(f"| **Database / Cache** | {', '.join(data_items)} |")

    # Authentication
    auth_items = []
    if info["has_pocket_id"]:
        auth_items.append("Pocket ID (OIDC SSO)")
    if info["has_oauth2_proxy"]:
        auth_items.append("OAuth2 Proxy")
    if auth_items:
        rows.append(f"| **Authentication** | {', '.join(auth_items)} |")

    # Observability
    obs_items = []
    if info["has_probe"]:
        obs_items.append("Blackbox Probe")
    if info["has_servicemonitor"]:
        obs_items.append("ServiceMonitor")
    if info["has_dashboard"]:
        obs_items.append("Grafana Dashboard")
    if obs_items:
        rows.append(f"| **Observability** | {', '.join(obs_items)} |")

    if not rows:
        return ""

    lines = [
        "## Deployed Resources",
        "",
        "| Component | Details |",
        "|---|---|",
    ]
    lines.extend(rows)
    return "\n".join(lines)


if __name__ == "__main__":
    import sys

    test_apps = (
        sys.argv[1:]
        if len(sys.argv) > 1
        else ["argocd", "qbittorrent", "paperless-ngx", "jellyfin"]
    )
    for app in test_apps:
        res = extract_app_resources(app)
        if res:
            print(f"=== {app} ===")
            print(format_resources_markdown(res))
            print()
