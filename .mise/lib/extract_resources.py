# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml",
# ]
# ///

import os
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_DOCS_DIR = (
    SCRIPT_DIR.parent.parent if SCRIPT_DIR.parent.name == ".mise" else SCRIPT_DIR.parent
)
DOCS_DIR = Path(
    os.environ.get("DOCS_DIR", os.environ.get("MISE_PROJECT_ROOT", DEFAULT_DOCS_DIR))
).resolve()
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


def discover_cluster_manifests(manifests_dir=None, cluster=None) -> list[tuple[str, Path]]:
    base = Path(manifests_dir) if manifests_dir is not None else MANIFESTS_DIR
    if cluster and cluster != "all":
        candidate = base / "clusters" / cluster / "manifests"
        return [(cluster, candidate)] if candidate.is_dir() else []

    clusters_root = base / "clusters"
    if not clusters_root.is_dir():
        return []

    return [(p.parent.name, p) for p in sorted(clusters_root.glob("*/manifests")) if p.is_dir()]


def extract_app_resources(app_name, manifests_dir=None, cluster=None):
    resolved_cluster = cluster
    app_dir = None

    if manifests_dir is not None:
        m_dir = Path(manifests_dir)
        if (
            resolved_cluster is None
            and m_dir.name == "manifests"
            and m_dir.parent.parent.name == "clusters"
        ):
            resolved_cluster = m_dir.parent.name
        candidate = m_dir / app_name
        if candidate.exists() and candidate.is_dir():
            app_dir = candidate
    else:
        for c_name, c_dir in discover_cluster_manifests(cluster=cluster):
            candidate = c_dir / app_name
            if candidate.exists() and candidate.is_dir():
                resolved_cluster = c_name
                app_dir = candidate
                break

    if app_dir is None:
        return None

    info: dict[str, Any] = {
        "cluster": resolved_cluster,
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
        "has_mariadb": False,
        "has_mongodb": False,
        "has_elasticsearch": False,
        "cnpg_clusters": [],
        "has_probe": False,
        "has_servicemonitor": False,
        "has_dashboard": False,
    }

    def add_compute(resources_dict):
        if not isinstance(resources_dict, dict):
            return
        requests = resources_dict.get("requests") or {}
        if not isinstance(requests, dict):
            return
        if requests.get("cpu"):
            info["total_cpu_req"] += parse_cpu(requests["cpu"])
        if requests.get("memory"):
            info["total_mem_req"] += parse_memory_bytes(requests["memory"])
        for k, v in requests.items():
            if "gpu" in str(k).lower():
                gpu_name = str(k).replace("gpu.", "").replace(".com", "")
                info["gpus"].append(f"{gpu_name}: {v}")

    def add_storage(pvc_name, sc, req_storage):
        if not req_storage:
            return
        sc = sc or "default"
        bytes_val = parse_memory_bytes(req_storage)
        if bytes_val <= 0:
            return
        info["pvcs"].append(
            {
                "name": pvc_name,
                "storageClass": sc,
                "storage": req_storage,
                "bytes": bytes_val,
            }
        )
        info["storage_classes"][sc] += bytes_val
        info["total_storage_bytes"] += bytes_val

    def inspect_containers(containers_list):
        if not isinstance(containers_list, list):
            return
        for c in containers_list:
            if not isinstance(c, dict):
                continue
            c_name = c.get("name", "")
            c_image = c.get("image", "")

            if "cloudflared" in c_name.lower() or "cloudflared" in c_image.lower():
                info["has_cloudflared"] = True
            if "oauth2-proxy" in c_name.lower() or "oauth2-proxy" in c_image.lower():
                info["has_oauth2_proxy"] = True
            if "gluetun" in c_name.lower() or "gluetun" in c_image.lower():
                info["has_gluetun"] = True
                for env_var in c.get("env") or []:
                    if isinstance(env_var, dict) and env_var.get("name") == "VPN_SERVICE_PROVIDER":
                        info["gluetun_vpn"] = env_var.get("value")

            add_compute(c.get("resources") or {})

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
            spec = doc.get("spec", {}) or {}

            # Observability
            if kind == "Probe":
                info["has_probe"] = True
            elif kind in ("ServiceMonitor", "PodMonitor"):
                info["has_servicemonitor"] = True
            elif kind == "GrafanaDashboard":
                info["has_dashboard"] = True

            # Auth
            elif kind == "PocketIDOIDCClient":
                info["has_pocket_id"] = True

            # PocketIDInstance (pocket-id-operator)
            elif kind == "PocketIDInstance":
                info["workloads"].append(f"{kind}/{name}")
                info["has_pocket_id"] = True
                add_compute(spec.get("resources") or {})
                route_spec = spec.get("route") or {}
                if route_spec.get("enabled"):
                    for pref in route_spec.get("parentRefs") or []:
                        if isinstance(pref, dict) and pref.get("name"):
                            info["gateways"].add(pref["name"])
                    app_url = spec.get("appUrl", "")
                    if app_url:
                        host = app_url.replace("https://", "").replace("http://", "").split("/")[0]
                        if host:
                            info["http_routes"].append(host)

            # CNPG Database
            elif kind == "Cluster" and "postgresql" in doc.get("apiVersion", ""):
                info["workloads"].append(f"{kind}/{name}")
                info["cnpg_clusters"].append(name)
                add_compute(spec.get("resources") or {})
                storage = spec.get("storage") or {}
                if isinstance(storage, dict) and storage.get("size"):
                    add_storage(
                        f"{name}-storage",
                        storage.get("storageClass", "local-path"),
                        storage.get("size"),
                    )
                wal_storage = spec.get("walStorage") or {}
                if isinstance(wal_storage, dict) and wal_storage.get("size"):
                    add_storage(
                        f"{name}-wal",
                        wal_storage.get("storageClass", "local-path"),
                        wal_storage.get("size"),
                    )

            # MariaDB Operator
            elif kind == "MariaDB":
                info["workloads"].append(f"{kind}/{name}")
                info["has_mariadb"] = True
                add_compute(spec.get("resources") or {})
                storage = spec.get("storage") or {}
                if isinstance(storage, dict) and storage.get("size"):
                    add_storage(
                        f"{name}-storage",
                        storage.get("storageClassName", "local-path"),
                        storage.get("size"),
                    )

            # Percona Server MongoDB
            elif kind == "PerconaServerMongoDB":
                info["workloads"].append(f"{kind}/{name}")
                info["has_mongodb"] = True
                for rs in spec.get("replsets") or []:
                    if not isinstance(rs, dict):
                        continue
                    add_compute(rs.get("resources") or {})
                    inspect_containers(rs.get("sidecars") or [])
                    vspec_pvc = (rs.get("volumeSpec") or {}).get("persistentVolumeClaim") or {}
                    req_storage = ((vspec_pvc.get("resources") or {}).get("requests") or {}).get(
                        "storage", ""
                    )
                    if req_storage:
                        add_storage(
                            f"{name}-{rs.get('name', 'rs0')}",
                            vspec_pvc.get("storageClassName", "local-path"),
                            req_storage,
                        )
                    for sub_key in ("hidden", "nonvoting", "arbiter"):
                        sub = rs.get(sub_key) or {}
                        if isinstance(sub, dict) and sub.get("enabled"):
                            add_compute(sub.get("resources") or {})
                            sub_pvc = (sub.get("volumeSpec") or {}).get(
                                "persistentVolumeClaim"
                            ) or {}
                            sub_storage = (
                                (sub_pvc.get("resources") or {}).get("requests") or {}
                            ).get("storage", "")
                            if sub_storage:
                                add_storage(
                                    f"{name}-{sub_key}",
                                    sub_pvc.get("storageClassName", "local-path"),
                                    sub_storage,
                                )
                sharding = spec.get("sharding") or {}
                if isinstance(sharding, dict) and sharding.get("enabled"):
                    cfg_rs = sharding.get("configsvrReplSet") or {}
                    add_compute(cfg_rs.get("resources") or {})
                    mongos = sharding.get("mongos") or {}
                    add_compute(mongos.get("resources") or {})
                logcollector = spec.get("logcollector") or {}
                if isinstance(logcollector, dict) and logcollector.get("enabled"):
                    add_compute(logcollector.get("resources") or {})

            # Elasticsearch (ECK)
            elif kind == "Elasticsearch":
                info["workloads"].append(f"{kind}/{name}")
                info["has_elasticsearch"] = True
                for ns in spec.get("nodeSets") or []:
                    if not isinstance(ns, dict):
                        continue
                    pod_spec = ((ns.get("podTemplate") or {}).get("spec")) or {}
                    inspect_containers(
                        (pod_spec.get("containers") or []) + (pod_spec.get("initContainers") or [])
                    )
                    for vct in ns.get("volumeClaimTemplates") or []:
                        vct_spec = vct.get("spec") or {}
                        req_storage = ((vct_spec.get("resources") or {}).get("requests") or {}).get(
                            "storage", ""
                        )
                        vct_name = (vct.get("metadata") or {}).get("name", name)
                        add_storage(
                            vct_name,
                            vct_spec.get("storageClassName", "default"),
                            req_storage,
                        )

            # Grafana (Grafana Operator)
            elif kind == "Grafana":
                info["workloads"].append(f"{kind}/{name}")
                dep_spec = ((spec.get("deployment") or {}).get("spec")) or {}
                tmpl_spec = ((dep_spec.get("template") or {}).get("spec")) or {}
                inspect_containers(
                    (tmpl_spec.get("containers") or []) + (tmpl_spec.get("initContainers") or [])
                )
                hr_spec = ((spec.get("httpRoute") or {}).get("spec")) or {}
                if hr_spec:
                    info["http_routes"].extend(hr_spec.get("hostnames") or [])
                    for pref in hr_spec.get("parentRefs") or []:
                        if isinstance(pref, dict) and pref.get("name"):
                            info["gateways"].add(pref["name"])

            # Prometheus & Alertmanager (Prometheus Operator)
            elif kind in ("Prometheus", "Alertmanager"):
                info["workloads"].append(f"{kind}/{name}")
                add_compute(spec.get("resources") or {})
                inspect_containers(
                    (spec.get("containers") or []) + (spec.get("initContainers") or [])
                )
                vct_spec = (
                    ((spec.get("storage") or {}).get("volumeClaimTemplate") or {}).get("spec")
                ) or {}
                if vct_spec:
                    req_storage = ((vct_spec.get("resources") or {}).get("requests") or {}).get(
                        "storage", ""
                    )
                    add_storage(
                        f"{name}-db",
                        vct_spec.get("storageClassName", "default"),
                        req_storage,
                    )

            # GarageCluster (Garage Operator)
            elif kind == "GarageCluster":
                info["workloads"].append(f"{kind}/{name}")
                storage = spec.get("storage") or {}
                add_compute(storage.get("resources") or spec.get("resources") or {})
                meta = storage.get("metadata") or {}
                if isinstance(meta, dict) and meta.get("size"):
                    add_storage(
                        f"{name}-metadata",
                        meta.get("storageClassName", "local-path"),
                        meta.get("size"),
                    )
                data_vol = storage.get("data") or {}
                if isinstance(data_vol, dict) and data_vol.get("size"):
                    add_storage(
                        f"{name}-data",
                        data_vol.get("storageClassName", "local-path"),
                        data_vol.get("size"),
                    )

            # Rook Ceph (CephCluster & CephFilesystem)
            elif kind == "CephCluster":
                info["workloads"].append(f"{kind}/{name}")
                res_map = spec.get("resources") or {}
                # Only count persistent daemon components (exclude one-shot jobs like cleanup/prepareosd/cmd-reporter)
                for daemon_key in (
                    "mgr",
                    "mgr-sidecar",
                    "mon",
                    "osd",
                    "crashcollector",
                    "logcollector",
                    "exporter",
                ):
                    if isinstance(res_map.get(daemon_key), dict):
                        add_compute(res_map[daemon_key])

            elif kind == "CephFilesystem":
                info["workloads"].append(f"{kind}/{name}")
                mds = spec.get("metadataServer") or {}
                if isinstance(mds, dict):
                    add_compute(mds.get("resources") or {})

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
                req_storage = spec.get("resources", {}).get("requests", {}).get("storage", "")
                add_storage(name, sc, req_storage)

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
                        req_storage = ((vct_spec.get("resources") or {}).get("requests") or {}).get(
                            "storage", ""
                        )
                        vct_name = (vct.get("metadata") or {}).get("name", name)
                        add_storage(vct_name, sc, req_storage)

                # Container inspections
                template_spec = (spec.get("template") or {}).get("spec") or {}
                containers = template_spec.get("containers") or []
                init_containers = template_spec.get("initContainers") or []
                inspect_containers(containers + init_containers)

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
        rows.append(f"| **Compute (Requests)** | `{cpu_str}` CPU / `{mem_str}` Memory |")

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
    if info.get("has_mariadb"):
        data_items.append("MariaDB")
    if info.get("has_mongodb"):
        data_items.append("Percona MongoDB")
    if info.get("has_elasticsearch"):
        data_items.append("Elasticsearch")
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

    args = sys.argv[1:]
    target_cluster = None
    test_apps = []
    i = 0
    while i < len(args):
        if args[i] == "--cluster" and i + 1 < len(args):
            target_cluster = args[i + 1]
            i += 2
        else:
            test_apps.append(args[i])
            i += 1

    if not test_apps:
        test_apps = ["argocd", "qbittorrent", "paperless-ngx", "jellyfin"]

    for app in test_apps:
        res = extract_app_resources(app, cluster=target_cluster)
        if res:
            header = f"{res['cluster']}/{app}" if res.get("cluster") else app
            print(f"=== {header} ===")
            print(format_resources_markdown(res))
            print()
