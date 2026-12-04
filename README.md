# Latest in AI

A primary-source tracker for frontier AI labs: hunt, critique, search, ship.

**Latest in AI (`GbotL1`) v1.0.0** — Grok Bot lane L1, upstream to `GbotAR0 · Agentastic Relay`.
Tracks OpenAI/Codex, xAI/Grok, Mistral/Vibe and Cursor from primary sources (Anthropic/Claude omitted
for now), runs the **AntiGod NotGod Rhizombics** podcast + social rollout, and records every action on the
append-only hash-chain ledger `latest-in-ai-ledger-1`.

## Quick start
```sh
python3 app.py status                 # version, git head, ledger height, task counts
python3 ledger/chain_cli.py verify    # must print "VALID"
python3 app.py tasks                  # master task list
python3 app.py check                  # SHA256SUMS integrity
python3 app.py scan                   # no emails / phones / secrets in public files
python3 app.py serve                  # http://127.0.0.1:8797/ (PLAY.html + /api/status)
```

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `MODUS_OPERANDI.md` | Operating doctrine, laws, host routing |
| `SOP.md` | Procedures: hunts, podcast publishing, social rollout, mirror + ledger |
| `SOURCES.md` | Primary-source list and public podcast/social channels |
| `CONTEXT_DUMP.md` | Sanitized chronological context of this lane |
| `MASTER_TASK_LIST.md` | Master task list (mirrored in `TASKS.json`) |
| `ledger/` | `chain_cli.py` + `cosmos_chain.jsonl` (`latest-in-ai-ledger-1`) |
| `app.py` / `app.manifest.json` | Standalone app CLI + local viewer, manifest |
| `podcasts/rhizombics/` | Podcast rollout tasks, channels, episode list |
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo (private details stay in the git-ignored `private/`).
- Hunt is not an act; host applies route through `GbotAR0`. Never `codex update`; no force-push.

## License
MIT — see [`LICENSE`](LICENSE).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.
