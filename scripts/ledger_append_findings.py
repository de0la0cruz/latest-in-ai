#!/usr/bin/env python3
"""Append one dated findings sentence to latest-in-ai-ledger-1 and re-verify VALID.

Usage (also: ./run.exe ledger-append-findings --sentence "..."):
  python3 scripts/ledger_append_findings.py --sentence "On 2026-12-04 verified findings ..."
      [--files a b] [--source-ref t167u] [--host box] [--actor agent] [--source-type action]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(APP, "ledger"))
import chain_cli  # noqa: E402


def append_findings(sentence, files=None, source_ref=None, host_name="box",
                    actor="agent", source_type="action"):
    ok, problems = chain_cli.verify(chain_cli.load())
    if not ok:
        return {"status": "INVALID", "stage": "before-append", "problems": problems}
    block = chain_cli.append(
        actor=actor,
        source_type=source_type,
        sentence=sentence,
        files=files or [],
        source_ref=source_ref,
        host=host_name,
    )
    blocks = chain_cli.load()
    ok, problems = chain_cli.verify(blocks)
    tip = blocks[-1] if blocks else {}
    return {
        "status": "VALID" if ok and blocks else "INVALID",
        "chain_id": chain_cli.CHAIN_ID,
        "appended_height": block["height"],
        "appended_hash": block["hash"],
        "tip_height": tip.get("height"),
        "tip_hash": tip.get("hash"),
        "blocks": len(blocks),
        "problems": problems,
        "sentence": block.get("sentence"),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", nargs="?", default="ledger-append-findings", help=argparse.SUPPRESS)
    p.add_argument("--sentence", required=True)
    p.add_argument("--files", nargs="*", default=[])
    p.add_argument("--source-ref", default="t167u")
    p.add_argument("--host", default="box")
    p.add_argument("--actor", default="agent", choices=chain_cli.ACTORS)
    p.add_argument("--source-type", default="action", choices=chain_cli.SOURCE_TYPES)
    args = p.parse_args(argv)
    result = append_findings(args.sentence, args.files, args.source_ref, args.host,
                             args.actor, args.source_type)
    print(json.dumps(result, indent=2))
    return 0 if result.get("status") == "VALID" else 1


if __name__ == "__main__":
    sys.exit(main())
