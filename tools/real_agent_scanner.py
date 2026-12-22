#!/usr/bin/env python3
"""
Real Local & Open-Source Agent Marketplace Scanner.
---------------------------------------------------
Read-only, factual diagnostic tool that:
1. Inspects localhost (127.0.0.1) for active local AI/LLM runtimes, MCP servers,
   and listening TCP sockets.
2. Queries real, public open-source agent registries & marketplaces over HTTPS:
   - Official MCP Registry (registry.modelcontextprotocol.io)
   - GitHub open-source agent / MCP repositories (api.github.com)
   - Hugging Face Spaces (huggingface.co/api/spaces)
   - Moltbook public API (www.moltbook.com/api/v1; uses MOLTBOOK_API_KEY if set)

Records only real, verifiable metadata and exact HTTP status/errors.
No fabricated threat levels, no external port scanning, no fictional labels.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import socket
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = "DAXDA-RealAgentScanner/1.0 (read-only metadata audit)"

KNOWN_LOCAL_ENDPOINTS = [
    {"name": "Ollama API", "port": 11434, "health_path": "/api/tags"},
    {"name": "LM Studio / OpenAI-compat", "port": 1234, "health_path": "/v1/models"},
    {"name": "vLLM / Local FastAPI", "port": 8000, "health_path": "/v1/models"},
    {"name": "OpenAI-compat / Local Gateway", "port": 3000, "health_path": "/"},
    {"name": "Helios Observer / Local HTTP", "port": 8080, "health_path": "/cockpit"},
    {"name": "Local Agent / Alt HTTP", "port": 8001, "health_path": "/"},
    {"name": "Local MCP SSE / HTTP", "port": 8765, "health_path": "/"},
]


def fetch_json(url: str, headers: dict[str, str] | None = None, timeout: float = 10.0) -> dict[str, Any]:
    """Fetch JSON from a public HTTPS endpoint and return status + parsed payload or error."""
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return {"ok": True, "status": resp.status, "data": json.loads(raw)}
    except urllib.error.HTTPError as e:
        err_body = ""
        try:
            err_body = e.read(300).decode("utf-8", errors="replace")
        except Exception:
            pass
        return {"ok": False, "status": e.code, "error": f"HTTP {e.code}: {e.reason}", "detail": err_body}
    except Exception as e:
        return {"ok": False, "status": None, "error": str(e)}


# --- Localhost Checks ---

def check_tcp_port(host: str, port: int, timeout: float = 0.5) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def probe_local_http(port: int, path: str, timeout: float = 1.0) -> dict[str, Any]:
    url = f"http://127.0.0.1:{port}{path}"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    req = urllib.request.Request(url, method="GET")
    try:
        with opener.open(req, timeout=timeout) as resp:
            body = resp.read(2048).decode("utf-8", errors="replace")
            result: dict[str, Any] = {"status": resp.status, "url": url}
            if path == "/api/tags":
                try:
                    data = json.loads(body)
                    result["models"] = [m.get("name") for m in data.get("models", [])]
                except json.JSONDecodeError:
                    pass
            elif path == "/v1/models":
                try:
                    data = json.loads(body)
                    result["models"] = [m.get("id") for m in data.get("data", [])]
                except json.JSONDecodeError:
                    pass
            return result
    except urllib.error.HTTPError as e:
        return {"status": e.code, "url": url}
    except Exception as e:
        return {"status": None, "url": url, "error": str(e)}


def list_listening_sockets() -> list[dict[str, Any]]:
    listeners: list[dict[str, Any]] = []
    try:
        proc = subprocess.run(
            ["lsof", "-iTCP", "-sTCP:LISTEN", "-P", "-n"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        for line in proc.stdout.strip().splitlines()[1:]:
            parts = line.split()
            if len(parts) < 9:
                continue
            listeners.append(
                {
                    "command": parts[0],
                    "pid": int(parts[1]) if parts[1].isdigit() else parts[1],
                    "user": parts[2],
                    "address": parts[8],
                }
            )
    except Exception as e:
        listeners.append({"error": f"Failed to query lsof: {e}"})
    return listeners


def list_ai_related_processes() -> list[dict[str, Any]]:
    keywords = ("ollama", "mcp", "vllm", "llama", "helios_observer", "uvicorn", "litellm")
    matches: list[dict[str, Any]] = []
    try:
        proc = subprocess.run(
            ["ps", "-eo", "pid,user,comm,args"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        for line in proc.stdout.strip().splitlines()[1:]:
            lower = line.lower()
            if "real_agent_scanner.py" in lower:
                continue
            if any(k in lower for k in keywords):
                parts = line.split(None, 3)
                if len(parts) == 4:
                    matches.append(
                        {
                            "pid": int(parts[0]) if parts[0].isdigit() else parts[0],
                            "user": parts[1],
                            "comm": parts[2],
                            "args": parts[3],
                        }
                    )
    except Exception as e:
        matches.append({"error": f"Failed to query ps: {e}"})
    return matches


# --- Public Open-Source Marketplace / Registry Scanners ---

def scan_mcp_registry(limit: int = 20) -> dict[str, Any]:
    url = f"https://registry.modelcontextprotocol.io/v0.1/servers?limit={limit}"
    res = fetch_json(url)
    if not res["ok"]:
        return {"source": "mcp_registry", "url": url, "ok": False, "status": res["status"], "error": res["error"]}

    raw_servers = res["data"].get("servers", []) if isinstance(res["data"], dict) else []
    items = []
    for entry in raw_servers:
        srv = entry.get("server", entry) if isinstance(entry, dict) else {}
        items.append(
            {
                "name": srv.get("name"),
                "version": srv.get("version"),
                "description": (srv.get("description") or "")[:200],
                "repository": (srv.get("repository") or {}).get("url") if isinstance(srv.get("repository"), dict) else None,
            }
        )
    return {"source": "mcp_registry", "url": url, "ok": True, "count": len(items), "items": items}


def scan_github_agents(limit: int = 20) -> dict[str, Any]:
    query = urllib.parse.quote("topic:mcp-server")
    url = f"https://api.github.com/search/repositories?q={query}&sort=updated&order=desc&per_page={limit}"
    headers = {}
    gh_token = os.environ.get("GITHUB_TOKEN")
    if gh_token:
        headers["Authorization"] = f"Bearer {gh_token}"
    res = fetch_json(url, headers=headers)
    if not res["ok"]:
        return {"source": "github", "url": url, "ok": False, "status": res["status"], "error": res["error"]}

    items = []
    for repo in res["data"].get("items", []):
        lic = repo.get("license") or {}
        items.append(
            {
                "name": repo.get("full_name"),
                "url": repo.get("html_url"),
                "description": (repo.get("description") or "")[:200],
                "stars": repo.get("stargazers_count"),
                "language": repo.get("language"),
                "license": lic.get("spdx_id") if isinstance(lic, dict) else None,
                "updated_at": repo.get("updated_at"),
                "archived": repo.get("archived"),
            }
        )
    return {"source": "github", "url": url, "ok": True, "count": len(items), "items": items}


def scan_huggingface_spaces(limit: int = 20) -> dict[str, Any]:
    url = f"https://huggingface.co/api/spaces?search=agent&sort=likes&direction=-1&limit={limit}"
    res = fetch_json(url)
    if not res["ok"]:
        return {"source": "huggingface_spaces", "url": url, "ok": False, "status": res["status"], "error": res["error"]}

    data = res["data"] if isinstance(res["data"], list) else []
    items = []
    for sp in data:
        space_id = sp.get("id")
        items.append(
            {
                "name": space_id,
                "url": f"https://huggingface.co/spaces/{space_id}" if space_id else None,
                "sdk": sp.get("sdk"),
                "likes": sp.get("likes"),
                "last_modified": sp.get("lastModified"),
            }
        )
    return {"source": "huggingface_spaces", "url": url, "ok": True, "count": len(items), "items": items}


def scan_moltbook(limit: int = 20) -> dict[str, Any]:
    """Query Moltbook public posts/agents API. Uses MOLTBOOK_API_KEY env var if set."""
    headers = {}
    api_key = os.environ.get("MOLTBOOK_API_KEY")
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    candidate_urls = [
        f"https://www.moltbook.com/api/v1/posts?sort=new&limit={limit}",
        f"https://www.moltbook.com/api/v1/submolts/api-directory/posts?limit={limit}",
    ]
    last_error: dict[str, Any] = {}
    for url in candidate_urls:
        res = fetch_json(url, headers=headers)
        if res["ok"]:
            payload = res["data"]
            raw_posts = (
                payload.get("posts")
                or payload.get("data")
                or (payload if isinstance(payload, list) else [])
            )
            items = []
            for p in raw_posts[:limit]:
                if not isinstance(p, dict):
                    continue
                author = p.get("author")
                author_name = author.get("name") if isinstance(author, dict) else author
                items.append(
                    {
                        "id": p.get("id"),
                        "title": (p.get("title") or "")[:200],
                        "author": author_name,
                        "submolt": (p.get("submolt") or {}).get("name")
                        if isinstance(p.get("submolt"), dict)
                        else p.get("submolt"),
                        "created_at": p.get("created_at") or p.get("createdAt"),
                        "upvotes": p.get("upvotes") or p.get("score"),
                    }
                )
            return {"source": "moltbook", "url": url, "ok": True, "count": len(items), "items": items}
        last_error = {"source": "moltbook", "url": url, "ok": False, "status": res["status"], "error": res["error"]}

    return last_error


def run_scan(include_marketplaces: bool = True, limit: int = 20) -> dict[str, Any]:
    active_endpoints: list[dict[str, Any]] = []
    for ep in KNOWN_LOCAL_ENDPOINTS:
        if check_tcp_port("127.0.0.1", ep["port"]):
            active_endpoints.append(
                {
                    "name": ep["name"],
                    "port": ep["port"],
                    "http": probe_local_http(ep["port"], ep["health_path"]),
                }
            )

    report: dict[str, Any] = {
        "scanned_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "local": {
            "active_known_endpoints": active_endpoints,
            "listening_tcp_sockets": list_listening_sockets(),
            "ai_runtime_processes": list_ai_related_processes(),
        },
        "marketplaces": {},
    }

    if include_marketplaces:
        report["marketplaces"] = {
            "mcp_registry": scan_mcp_registry(limit=limit),
            "github": scan_github_agents(limit=limit),
            "huggingface_spaces": scan_huggingface_spaces(limit=limit),
            "moltbook": scan_moltbook(limit=limit),
        }

    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Factual read-only scanner for local AI runtimes and real public agent marketplaces."
    )
    parser.add_argument("--local-only", action="store_true", help="Skip public marketplace API queries.")
    parser.add_argument("--limit", type=int, default=20, help="Max items per marketplace source (default: 20).")
    parser.add_argument(
        "--out",
        default=os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "outputs",
            "real_agent_scan_report.json",
        ),
        help="Path to write the JSON report.",
    )
    args = parser.parse_args()

    report = run_scan(include_marketplaces=not args.local_only, limit=args.limit)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"Scan complete ({report['scanned_at_utc']})")
    print(f"  Local active endpoints  : {len(report['local']['active_known_endpoints'])}")
    print(f"  Local TCP listeners     : {len(report['local']['listening_tcp_sockets'])}")
    print(f"  Local AI/MCP processes  : {len(report['local']['ai_runtime_processes'])}")
    for name, m in report["marketplaces"].items():
        if m.get("ok"):
            print(f"  Marketplace [{name:18s}]: OK ({m.get('count', 0)} entries)")
        else:
            print(f"  Marketplace [{name:18s}]: FAILED ({m.get('error')})")
    print(f"  Report saved to         : {args.out}")


if __name__ == "__main__":
    main()
