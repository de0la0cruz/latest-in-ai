# Latest in AI — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Morning hunt** — Scan the source list for anything new since the last run.
2. **Primary only** — Keep items with a primary source link; drop rumours and reposts.
3. **Critic pass** — Summarise each item in two lines and rate its significance 1–5.
4. **Search** — Answer follow-up questions from the collected sources only.
5. **Ship** — Prepare the digest; publish only after the owner approves.

## Wednesday auto-digest
After the Wednesday hunt: append verified findings (`./run.exe ledger-append-findings`), `python3 app.py scan`, refresh `SHA256SUMS`, commit locally, hand the SHA to GbotAR0 (do not push from the box), and write a proposal-only per-host brief with `./run.exe upgrade-diff --append-ledger`.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.
