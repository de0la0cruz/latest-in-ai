#!/usr/bin/env python3
"""Latest in AI (GbotL1) — standalone app. Zero dependencies, Python 3.9+.

Usage:
  python3 app.py status          # version, ledger tip, task counts
  python3 app.py docs            # list linked documents
  python3 app.py tasks [GROUP]   # master tasks (rhizombics-100|social-rollout|frontier-hunt|app-ledger)
  python3 app.py verify          # ledger hash-chain verify (VALID / INVALID)
  python3 app.py check           # verify SHA256SUMS against tracked files
  python3 app.py sums            # regenerate SHA256SUMS
  python3 app.py scan            # secret / personal-data scan of public files
  python3 app.py serve [PORT]    # local read-only viewer on 127.0.0.1 (default 8797)
"""
import hashlib
import http.server
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ledger"))
import chain_cli  # noqa: E402

DOCS = ["README.md", "MODUS_OPERANDI.md", "SOP.md", "SOURCES.md", "CONTEXT_DUMP.md",
        "MASTER_TASK_LIST.md", "INSTRUCTIONS.md", "REFERENCE.md", "SOP-OllamaDefault.md",
        "CONTRIBUTING.md", "podcasts/rhizombics/MASTER_TASK_LIST.md",
        "podcasts/rhizombics/CHANNELS_AND_LINKS.md", "podcasts/rhizombics/EPISODES_100_001.md"]
SKIP_DIRS = {".git", "private", "__pycache__"}
SKIP_FILES = {"claude-backend.json", "execution-log.md"}
SUMS = "SHA256SUMS"


def manifest():
    with open(os.path.join(HERE, "app.manifest.json"), encoding="utf-8") as fh:
        return json.load(fh)


def tracked_files():
    out = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(root, f), HERE)
            if rel == SUMS or f.endswith(".pyc") or f == ".DS_Store" or f in SKIP_FILES or rel in SKIP_FILES:
                continue
            out.append(rel)
    return sorted(out)


def sha(path):
    h = hashlib.sha256()
    with open(os.path.join(HERE, path), "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_sums():
    lines = ["%s  %s" % (sha(p), p) for p in tracked_files()]
    with open(os.path.join(HERE, SUMS), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote %s (%d files)" % (SUMS, len(lines)))
    return 0


def cmd_check():
    bad, n = [], 0
    with open(os.path.join(HERE, SUMS), encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            digest, path = line.rstrip("\n").split("  ", 1)
            n += 1
            if not os.path.exists(os.path.join(HERE, path)) or sha(path) != digest:
                bad.append(path)
    print(json.dumps({"status": "OK" if not bad else "MISMATCH", "files": n, "mismatches": bad}, indent=2))
    return 0 if not bad else 1


def cmd_verify():
    blocks = chain_cli.load()
    ok, problems = chain_cli.verify(blocks)
    tip = blocks[-1] if blocks else {}
    print(json.dumps({"chain_id": chain_cli.CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                      "height": tip.get("height"), "tip_hash": tip.get("hash"), "problems": problems}, indent=2))
    return 0 if ok and blocks else 1


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w/.-])\+?1?[\s.-]?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\w/])")
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|xai-[A-Za-z0-9]{20,}"
                    r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AG_NG_GITHUB_TOKEN\s*=)")


def cmd_scan():
    hits = []
    for p in tracked_files():
        if p == "app.py":
            continue
        try:
            text = open(os.path.join(HERE, p), encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for kind, rx in (("email", EMAIL), ("phone", PHONE), ("secret", SECRET)):
            for m in rx.finditer(text):
                hits.append({"file": p, "kind": kind, "match": m.group(0)[:12] + "…"})
    print(json.dumps({"status": "CLEAN" if not hits else "FOUND", "hits": hits}, indent=2))
    return 0 if not hits else 1


def cmd_tasks(group=None):
    with open(os.path.join(HERE, "TASKS.json"), encoding="utf-8") as fh:
        t = json.load(fh)
    for task in t.get("master_tasks", []):
        if group and task["group"] != group:
            continue
        print("%-6s %-16s %-22s %s" % (task["id"], task["group"], task["status"], task["title"]))
    return 0


def git_head():
    try:
        return subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return None


def status():
    m = manifest()
    blocks = chain_cli.load()
    ok, _ = chain_cli.verify(blocks)
    with open(os.path.join(HERE, "TASKS.json"), encoding="utf-8") as fh:
        tasks = json.load(fh).get("master_tasks", [])
    counts = {}
    for t in tasks:
        k = t["status"].split(" ")[0]
        counts[k] = counts.get(k, 0) + 1
    return {"app": m["title"], "agent": m["agent"], "version": m["version"], "git_head": git_head(),
            "ledger": {"chain_id": chain_cli.CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                       "height": blocks[-1]["height"] if blocks else None},
            "tasks": counts, "repo": m["repo"]}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=HERE, **kw)

    def do_GET(self):
        if self.path.startswith("/api/status"):
            body = json.dumps(status(), indent=2).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path in ("/", ""):
            self.path = "/PLAY.html"
        if any(seg in self.path for seg in ("/.git", "/private")):
            self.send_error(404)
            return
        return super().do_GET()


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "status":
        print(json.dumps(status(), indent=2))
        return 0
    if cmd == "docs":
        for d in DOCS:
            print(("ok   " if os.path.exists(os.path.join(HERE, d)) else "MISS ") + d)
        return 0
    if cmd == "tasks":
        return cmd_tasks(argv[2] if len(argv) > 2 else None)
    if cmd == "verify":
        return cmd_verify()
    if cmd == "check":
        return cmd_check()
    if cmd == "sums":
        return cmd_sums()
    if cmd == "scan":
        return cmd_scan()
    if cmd == "serve":
        port = int(argv[2]) if len(argv) > 2 else 8797
        print("Latest in AI on http://127.0.0.1:%d/ (Ctrl-C to stop)" % port)
        http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
