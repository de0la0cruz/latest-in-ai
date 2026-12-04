# Master Task List — Latest in AI (`GbotL1`)

Updated Thu Dec 3, 2026, 4:05 PM (America/Detroit). Machine-readable copy: [`TASKS.json`](TASKS.json).
Podcast detail: [`podcasts/rhizombics/MASTER_TASK_LIST.md`](podcasts/rhizombics/MASTER_TASK_LIST.md) (kept in sync).
Status keys: `done` · `in_progress` · `blocked` · `waiting_owner` · `queued` · `routine`.

## A. AntiGod NotGod Rhizombics — 100-episode podcast (`rhizombics-100`)
| ID | Task | Status |
|---|---|---|
| RZ-01 | Spotify show created; **100–076 live (25/100)**; RSS active | done |
| RZ-02 | Spotify 075–001 (34 staged on box: 055–047, 025–001) | in_progress |
| RZ-03 | Pull 41 missing MP4s (075–056, 046–026) from the Mini | queued |
| RZ-04 | Decide narration for 075–001: original vs. revoice (Ava) | waiting_owner |
| RZ-05 | YouTube Podcast playlist on `@Daidalos_Zeus`; **100, 099 public** | done |
| RZ-06 | YouTube 098–001 via daily **4:00 PM ET** routine (self-removes at 100/100) | routine |
| RZ-07 | Apple Podcasts Connect draft created; Content Rights saved | done |
| RZ-08 | Decide Apple-only shuffled RSS (random order, 100 first) vs. Spotify RSS as-is | waiting_owner |
| RZ-09 | Click **Publish** on Apple once processing finishes; confirm all 100 present | blocked (Apple processing) |
| RZ-10 | Follow/favorite the show: Spotify followed; YouTube owned; Apple after Publish | in_progress |
| RZ-11 | Docs folder `podcasts/rhizombics/` committed (`50b1fc0`) | done |

## B. Post-podcast social rollout queue (`social-rollout`)
Starts when the podcast rollout finishes. Post to **all** lanes; connector first, Chrome fallback.
| ID | Task | Status |
|---|---|---|
| SO-01 | Lift the social-posting hold (approved by Edgar Dec 3) | queued |
| SO-02 | IG `@edgar.dela.cruz`: sign-in / device approval (Edgar, 1:1 chat) | waiting_owner |
| SO-03 | Threads `@pure_atheologist`: post the held Bieber video | queued |
| SO-04 | Rhizome 075–001 on X, Facebook, IG ×2, Bluesky, YouTube, Threads | queued |
| SO-05 | Reconnect Buffer IG `@pure_atheologist` (Chrome fallback meanwhile) | waiting_owner |
| SO-06 | New series: track every episode/post in the manifest below | queued |
| SO-07 | Keep the posted / not-posted manifest current after every post | routine |

## C. Posted / not-posted manifest (summary)
| Item | X | Facebook | IG pure | IG edgar | Bluesky | YouTube | Threads | Spotify | Apple |
|---|---|---|---|---|---|---|---|---|---|
| Rhizome 100–076 | posted | see STATUS | posted | not posted | posted | 100–099 posted | not posted | posted | draft |
| Rhizome 075–001 | not posted | not posted | not posted | not posted | not posted | not posted | not posted | not posted | draft |
| Bieber video | — | — | — | — | — | — | held | — | — |
| New series | tracking starts at first post | | | | | | | | |
Per-episode URLs live in the private workspace status file and `podcasts/rhizombics/EPISODES_100_001.md`.

## D. Frontier AI hunts (`frontier-hunt`)
| ID | Task | Status |
|---|---|---|
| FA-01 | Wednesday 4:52 AM ET full look (OpenAI/Codex, xAI/Grok, Mistral/Vibe, Cursor) then auto-digest: append verified findings to the ledger, scan, SHA256SUMS, local commit, hand push to GbotAR0, write apply brief via `./run.exe upgrade-diff` | routine |
| FA-02 | Tuesday 4:00 PM ET app search + offline app rebuild | routine |
| FA-03 | Keep Claude/Anthropic omitted from hunts (minimal-use ancillary tool only) | done (standing rule) |
| FA-04 | Nov 25 Studio + Mini APPLY gap items: per-host receipts via GbotAR0 / REGEX | waiting (hosts) |
| FA-05 | `./run.exe upgrade-diff` + `ledger-append-findings` wiring; box Ollama 32k context (Edgar t167u) | done (2026-12-04, box measured; brief is proposal-only) |

## E. App, ledger & mirrors (`app-ledger`)
| ID | Task | Status |
|---|---|---|
| AP-01 | MODUS_OPERANDI, SOP, SOURCES, CONTEXT_DUMP, MASTER_TASK_LIST | done |
| AP-02 | Cosmos hash-chain ledger `latest-in-ai-ledger-1` + `chain_cli.py verify` = VALID | done |
| AP-03 | `app.py`, `PLAY.html`, `app.manifest.json`, `SHA256SUMS` | done |
| AP-04 | Push to `de0la0cruz/latest-in-ai` `main` | done |
| AP-05 | Hub pointer `GbotAR0/apps/latest-in-ai/` updated | done |
| AP-06 | Mirror to Studio, box, Mini, Air and verify | done (see ledger `mirror_sync`) |
| AP-07 | Add rollout to `GbotAR0/apps/master-task-list` | queued |

### Standing Voice Policy (`LIA-VOICE-ELEVENLABS`, Locked 2026-12-03)
- All video and podcast voice narration uses **ElevenLabs AI (Creator subscription)** via Chrome on the box (female or male voices in French or English as specified); podcast execution is tracked in `antigod-notgod-rhizombics-podcast`.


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

### P0 - Edge Control Room schematic (`LIA-EDGE-CONTROL-ROOM`, 2026-12-03)
- Adopted schematic (see SOP.md). Next command after the comprehensive rhizome `.md` list of all apps: track Cloudflare Agents SDK / Durable Objects updates and hand GbotAR0 apply briefs for DO group facets, `/topology`, registry generation, `LAST_EDGE.json` heartbeats, domain lock, and Cloudflare Access.
