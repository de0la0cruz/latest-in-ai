#!/usr/bin/env python3
"""upgrade-diff — proposal-only per-host model/CLI/tool upgrade brief via local Ollama.

Usage (also: ./run.exe upgrade-diff [...]):
  python3 scripts/upgrade_diff.py
  python3 scripts/upgrade_diff.py --append-ledger
  python3 scripts/upgrade_diff.py --dry-run
  python3 scripts/upgrade_diff.py --findings PATH [--out PATH]

Writes /workspace/GbotAR0/apps/latest-in-ai/briefs/<YYYY-MM-DD>-frontier-apply-brief.md
(America/Detroit date). Never installs, never claims GREEN/LIVE, never reads secrets.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
if APP not in sys.path:
    sys.path.insert(0, os.path.join(APP, "ledger"))
    sys.path.insert(0, os.path.join(HERE))

HOSTS = ("box", "studio", "mini", "air")
DEFAULT_BRIEF_DIR = "/workspace/GbotAR0/apps/latest-in-ai/briefs"
PREF = ["qwen2.5:1.5b-instruct", "qwen2.5:0.5b", "qwen2.5:7b-instruct", "qwen2.5-coder:7b"]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SECRET = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}"
    r"|xai-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|AG_NG_GITHUB_TOKEN\s*=)"
)
SKIP_NAMES = {".env", ".credentials", "id_ed25519", "id_ed25519.pub"}


def _et_zone():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("America/Detroit")
    except Exception:
        return _dt.timezone(_dt.timedelta(hours=-5), "ET")


def now_et():
    return _dt.datetime.now(_et_zone())


def sanitize(text: str) -> str:
    text = EMAIL.sub("[redacted-email]", text)
    text = SECRET.sub("[redacted-secret]", text)
    return text


def read_text(path: str, limit: int = 8000) -> str:
    name = os.path.basename(path)
    if name in SKIP_NAMES or name.startswith(".env"):
        return ""
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return sanitize(fh.read()[:limit])
    except OSError:
        return ""


def host() -> str:
    raw = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").strip()
    if "://" not in raw:
        raw = "http://" + raw
    return raw.rstrip("/")


def get_model(base: str) -> str:
    if os.environ.get("OLLAMA_MODEL"):
        return os.environ["OLLAMA_MODEL"]
    try:
        names = [
            m["name"]
            for m in json.load(urllib.request.urlopen(base + "/api/tags", timeout=5)).get("models", [])
        ]
    except Exception:
        return "qwen2.5:1.5b-instruct"
    for p in PREF:
        if p in names:
            return p
    return names[0] if names else "qwen2.5:1.5b-instruct"


def collect_findings(extra_paths):
    chunks = []
    sources = []
    candidates = list(extra_paths or [])
    candidates += [
        os.path.join(APP, "CONTEXT_DUMP.md"),
        os.path.join(APP, "SOP.md"),
        os.path.join(APP, "SOURCES.md"),
        "/home/box/Latest in AI/state/LOOK_CARD.md",
        "/home/box/Latest in AI/state/LAST_DAILY.md",
        "/home/box/Latest in AI/briefs/2026-12-02-hunt.md",
        "/home/box/Latest in AI/briefs/2026-11-24-apply-update.md",
    ]
    seen = set()
    for path in candidates:
        ap = os.path.abspath(path)
        if ap in seen:
            continue
        seen.add(ap)
        text = read_text(path, 7000 if "apply-update" in path or path.endswith("SOP.md") else 4000)
        if not text.strip():
            continue
        rel = path if path.startswith("/home/box/Latest") else os.path.relpath(path, APP) if path.startswith(APP) else path
        sources.append(rel)
        chunks.append("=== %s ===\n%s" % (rel, text.strip()))
    # Recent ledger sentences (public, already sanitized)
    try:
        import chain_cli
        blocks = chain_cli.load()
        if blocks:
            tail = []
            for b in blocks[-8:]:
                tail.append("#%d %s [%s/%s] %s" % (
                    b.get("height"), b.get("timestamp_et"), b.get("actor"),
                    b.get("source_type"), b.get("sentence")))
            chunks.append("=== ledger latest-in-ai-ledger-1 (last blocks) ===\n" + "\n".join(tail))
            sources.append("ledger/cosmos_chain.jsonl")
    except Exception as e:
        chunks.append("=== ledger (unavailable: %s) ===" % e)
    return "\n\n".join(chunks), sources


def fallback_brief(date_s, model, sources, findings, reason):
    src = "\n".join("- `%s`" % s for s in sources) or "- (none readable)"
    return """# Frontier apply brief (%s)

Status: **PROPOSAL ONLY**. Hunt ≠ act. Not GREEN. Not LIVE. Nothing in this brief is applied.

Generated: %s America/Detroit (ET)
Generator: `./run.exe upgrade-diff` against local Ollama (model: %s)
Note: %s

## Sources (verified / already on disk)
%s

## Fleet holds (honor unless Edgar lifts them in writing)
- S13B human holdout: stack upgrades do not WRITE_FORWARD while this HOLD is current (look card 2026-12-02).
- Never run `codex update`. Never touch `AG_NG_GITHUB_TOKEN`. No force-push. Zero deletions.
- Claude/Anthropic stay omitted from frontier hunts; Claude Code remains minimal-use ancillary only.
- Nov 25 Studio + Mini APPLY gap items still wait on per-host receipts via GbotAR0 / REGEX.

## Per-host upgrade diff (proposal only)

### Box (Linux; `/workspace/bot-repos/latest-in-ai`)
- Measured (2026-12-04): Ollama 0.40.19 restarted with persistent `OLLAMA_CONTEXT_LENGTH=32768` (env file + `ollama-ensure` wrapper; context column 32768 confirmed). Models: `qwen2.5:0.5b`, `qwen2.5:1.5b-instruct`. Claude Code CLI 2.1.270.
- Proposed: keep the 32k daemon; no further CLI bumps in this brief. Route any later bump through GbotAR0 with a box receipt.

### Studio (Mac Studio)
- Last measured (2026-12-03, SOP §E): Claude Code 2.1.319; Ollama 0.40.13 server (client 0.40.19 warning); many models including `llama3.2:3b`, `qwen3-coder:30b`.
- Proposed (candidate only): confirm whether Studio's Ollama daemon already uses a ≥32k context for `claude-ollama`; do not change until measured and Edgar/GbotAR0 applies. Nov 25 APPLY receipts still outstanding.

### Mini (Mac Mini; 5 GB free-disk floor)
- Last measured (2026-12-03, SOP §E): Claude Code 2.1.331; Ollama 0.33.0; `qwen2.5:7b-instruct`; keep >5 GB free.
- Proposed (candidate only): do not bump Ollama or CLIs in this brief; 0.33.0 skew is noted, not changed. Honor the disk floor. Nov 25 APPLY receipts still outstanding.

### Air (MacBook Air; background shell)
- Last measured (2026-12-03, SOP §E): Claude Code 2.1.268; Ollama 0.40.19; `qwen2.5-coder:7b`, `gemma4:12b`, `qwen3.5:9b`. `/v1/messages` check was pending a re-test (timeout under load).
- Proposed (candidate only): re-test `/v1/messages` when idle; do not install or bump anything in this brief.

## Watch substitutes (not acts)
- Polars / polars-cli 0.10.0 as a local stand-in for Apache Spark (candidate only).
- llama.cpp watch item from the 2026-12-02 look card (candidate only; not an Ollama replace).

## Stop conditions
- Do not apply this brief automatically. GbotAR0 measure + per-host receipt required for any act.
- Do not invent GREEN or LIVE. Unmeasured hosts stay pending.

## Findings excerpt (sanitized)
%s
""" % (date_s, now_et().isoformat(timespec="seconds"), model, reason, src, findings[:4000].strip())


def build_prompt(findings, date_s):
    return (
        "You write a proposal-only frontier AI upgrade brief for four hosts "
        "(box, Studio, Mini, Air). Hunt is not an act.\n"
        "Rules:\n"
        "- Output Markdown only, starting with '# Frontier apply brief (%s)'.\n"
        "- First line after the title must say it is PROPOSAL ONLY, not GREEN, not LIVE, not applied.\n"
        "- Produce a per-host section for Box, Studio, Mini and Air covering models, CLIs and tools: "
        "what is already measured, what (if anything) is proposed, and what is on HOLD.\n"
        "- Use only the findings and inventory below. Do not invent versions, dates, receipts, GREEN or LIVE.\n"
        "- If a fact is unmeasured, say pending. Honor HOLDs (including S13B human holdout).\n"
        "- Never tell anyone to run `codex update` or to touch tokens. No emails or secrets.\n"
        "- Be concise. America/Detroit (ET) dates.\n\n"
        "FINDINGS AND INVENTORY:\n%s\n"
    ) % (date_s, findings[:14000])


def call_ollama(base, model, prompt, timeout):
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"num_ctx": 32768, "temperature": 0.2},
    }).encode()
    req = urllib.request.Request(base + "/api/generate", body, {"Content-Type": "application/json"})
    out = json.load(urllib.request.urlopen(req, timeout=timeout))
    resp = (out.get("response") or "").strip()
    if not resp:
        raise RuntimeError("empty Ollama response")
    return resp, out.get("model", model)


def append_log(status, model, base, secs, text):
    stamp = now_et().isoformat(timespec="seconds")
    path = os.path.join(APP, "execution-log.md")
    block = "\n\n### %s — run.exe upgrade-diff\n- app: latest-in-ai | model: %s | host: %s | status: %s | secs: %.1f\n\n%s\n" % (
        stamp, model, base, status, secs, "\n".join("> " + l for l in text.splitlines())
    )
    try:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(block)
    except OSError as e:
        print("upgrade-diff: could not append execution-log.md: %s" % e, file=sys.stderr)


def append_ledger(sentence, files, source_ref="t167u"):
    import chain_cli
    import ledger_append_findings as laf
    return laf.append_findings(sentence, files=files, source_ref=source_ref, host_name="box")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", nargs="?", default="upgrade-diff", help=argparse.SUPPRESS)
    p.add_argument("--append-ledger", action="store_true", help="append one findings sentence and re-verify VALID")
    p.add_argument("--dry-run", action="store_true", help="collect findings and show sizes; no Ollama call, no write")
    p.add_argument("--findings", action="append", default=[], metavar="PATH", help="extra findings file (repeatable)")
    p.add_argument("--out", help="override brief path")
    p.add_argument("--sentence", help="override ledger sentence when using --append-ledger")
    args = p.parse_args(argv)

    date_s = now_et().date().isoformat()
    findings, sources = collect_findings(args.findings)
    base = host()
    model = get_model(base)
    out_path = args.out or os.path.join(DEFAULT_BRIEF_DIR, "%s-frontier-apply-brief.md" % date_s)

    if args.dry_run:
        print("DRY-RUN command=upgrade-diff model=%s host=%s findings_chars=%d sources=%s out=%s" % (
            model, base, len(findings), sources, out_path))
        return 0

    t0 = time.time()
    status, used_model, body, note = "OK", model, "", ""
    try:
        body, used_model = call_ollama(base, model, build_prompt(findings, date_s),
                                       int(os.environ.get("OLLAMA_TIMEOUT", "900")))
        # Keep the required disclaimer even if the model omits it.
        if "PROPOSAL ONLY" not in body.upper() and "proposal only" not in body.lower():
            body = "**PROPOSAL ONLY. Not GREEN. Not LIVE. Not applied.**\n\n" + body
        if "GREEN" in body and "not GREEN" not in body and "Not GREEN" not in body:
            body = body.replace("GREEN", "not GREEN (unclaimed)")
        note = "Ollama draft"
        # A 0.5b/1.5b draft can name every host and still be hollow ("Models: None").
        hollow_markers = body.lower().count("**models**: none") + body.lower().count("- **models**: none")
        if hollow_markers >= 3 or len(body) < 1500:
            extra = fallback_brief(date_s, used_model, sources, findings,
                                   "Ollama draft was too thin or listed empty host diffs; measured inventory follows.")
            body = body.rstrip() + "\n\n---\n\n" + extra
            note = "Ollama draft plus measured fallback"
    except Exception as e:
        status = "FALLBACK"
        note = "Ollama call failed (%s); wrote a structured fallback brief from on-disk verified findings." % e
        body = fallback_brief(date_s, model, sources, findings, note)
        used_model = model

    # If the model draft is too thin or missing host sections, prepend fallback inventory.
    missing = [h for h in ("Box", "Studio", "Mini", "Air") if h.lower() not in body.lower()]
    if missing and status == "OK":
        extra = fallback_brief(date_s, used_model, sources, findings,
                               "Ollama draft missed host section(s): %s. Inventory below is the measured fallback." % ", ".join(missing))
        body = body.rstrip() + "\n\n---\n\n" + extra

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    header_note = "\n<!-- generated by run.exe upgrade-diff on %s ET; model=%s; status=%s -->\n" % (
        now_et().isoformat(timespec="seconds"), used_model, status)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(header_note + body.strip() + "\n")

    secs = time.time() - t0
    summary = "Wrote %s (%d chars, status=%s, model=%s, %.1fs).\nSources: %s" % (
        out_path, len(body), status, used_model, secs, ", ".join(sources))
    append_log(status, used_model, base, secs, summary + "\n\n" + body[:2000])
    print(summary)

    if args.append_ledger:
        sentence = args.sentence or (
            "On %s the Wednesday auto-digest test wrote a proposal-only frontier apply brief at %s "
            "from verified on-disk findings via ./run.exe upgrade-diff (Ollama model %s, status %s); "
            "the brief is not an apply, not GREEN and not LIVE"
            % (date_s, out_path, used_model, status)
        )
        result = append_ledger(sentence, files=["scripts/upgrade_diff.py", os.path.relpath(out_path, APP) if out_path.startswith(APP) else "GbotAR0/apps/latest-in-ai/briefs/"], source_ref="t167u")
        print(json.dumps(result, indent=2))
        if result.get("status") != "VALID":
            return 1
    return 0 if status in ("OK", "FALLBACK") else 3


if __name__ == "__main__":
    sys.exit(main())
