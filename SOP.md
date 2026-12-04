# SOP — Latest in AI (`GbotL1`)

Standard Operating Procedures. Doctrine: [`MODUS_OPERANDI.md`](MODUS_OPERANDI.md). Times are America/Detroit (ET).
Every real action ends with a ledger append (§D.3) and `verify` = `VALID`.

---
## A. Frontier AI hunts (primary sources only)

**Cadence**
| Routine | When | Mode |
|---|---|---|
| Frontier AI Wednesday look | Wed 4:52 AM ET | full scan (`bin/hunt daily`, ~72h window) then the auto-digest below |
| Latest in AI app Tuesday search | Tue 4:00 PM ET | app search; edits the Latest in AI Page; rebuilds offline app + zip on the box |
| Weekly deep synthesis | Monday | `bin/hunt weekly` (7-day synthesis) |
| Morning micro-scan | parked | re-enable only if Edgar asks |

**Steps**
1. Pull every source in [`SOURCES.md`](SOURCES.md) §A–§E (OpenAI/Codex, xAI/Grok, Mistral/Vibe, Cursor; Claude omitted from hunts; see §E for its ancillary-tool role).
2. Keep only items with a first-party link; drop rumours, reposts and recaps.
3. Critic pass: classify each item (LAB, HARNESS, SEAM, UPGRADE, HOST, SUBSTITUTE, HOLD), two-line summary, significance 1–5.
4. Gate: hunt ≠ act; no invented GREEN/LIVE; HOLDs intact; Claude dropped.
5. Write the look card (`state/LOOK_CARD.md` in the private pack) and deliver it to Edgar casually.
6. If Edgar approves an apply: build the per-host packet (versions, install commands, fallback pins,
   "never `codex update`") and route it to `GbotAR0`; require a separate receipt per host.
7. If fetches fail: use the manual search checklist, then Chrome on the box.

**Wednesday auto-digest** (after the hunt, starting 2026-12-04; Edgar "Yes apply" / t167u). Hunt ≠ act.
1. Keep only verified, first-party findings from steps 1–5; honor HOLDs; do not invent GREEN or LIVE.
2. Append one dated findings sentence to `latest-in-ai-ledger-1` with `./run.exe ledger-append-findings --sentence "…"` (or `python3 ledger/chain_cli.py append …`) and confirm `verify` = `VALID`.
3. `python3 app.py scan` must be `CLEAN`.
4. Regenerate `SHA256SUMS` (`python3 app.py sums`) and run `python3 app.py check`.
5. Local commit on `main`. The box has no `gh` auth — do not push from the box.
6. Hand the commit SHA to `GbotAR0` for the GitHub push and 4-host mirror.
7. Write a proposal-only per-host model/CLI/tool upgrade brief with `./run.exe upgrade-diff --append-ledger`. It calls local Ollama and writes `GbotAR0/apps/latest-in-ai/briefs/<YYYY-MM-DD>-frontier-apply-brief.md` (America/Detroit date). The brief is not an apply; any act still needs Edgar's OK and a separate receipt per host. Never run `codex update`.

---
## B. Rhizombics 100-episode podcast publishing

Show: **AntiGod NotGod Rhizombics** · episodes 100 → 001 · links in `podcasts/rhizombics/CHANNELS_AND_LINKS.md`.

1. **Stage** each episode under `NNN/{video.mp4,title.txt,description.txt,caption.txt}` (media is never committed).
   Voice: 100–076 revoiced (edge-tts Ava); 075–001 original narration unless Edgar asks for a revoice.
2. **Spotify for Creators**: upload in series order 100 → 001; confirm each episode is public on
   the show page. The RSS feed `https://anchor.fm/s/11aec97ec/podcast/rss` updates automatically.
3. **YouTube Podcast** (`@Daidalos_Zeus`, playlist `PLPowP6Rd0NRY`):
   - Upload in series order until "Daily upload limit reached".
   - Routine **YouTube AntiGod NotGod Rhizombics daily upload** runs every day at **4:00 PM ET**
     (up to 30 min late), uploads the next missing episodes, reports progress, asks for a fresh sign-in
     if YouTube needs one, and removes itself once all 100 are public. Never click "Verify" on YouTube.
4. **Apple Podcasts**: Podcasts Connect draft from RSS → Content Rights → wait for processing →
   **Publish**. Order on Apple only = random (100 first, then the other 99 shuffled, all present).
   Requires an Apple-only shuffled RSS feed (same audio) — build it only after Edgar confirms.
5. Update `podcasts/rhizombics/EPISODES_100_001.md` and the master task list after every batch.
6. Rate-limited platforms wait for the next window; never bypass a cap.

---
## C. Social media rollout & posted / not-posted manifest

1. Hold stays until the podcast rollout finishes; then post to **all** lanes:
   X `@pornotheologist`, Facebook AntiGod NotGod, IG `@pure_atheologist`, IG `@edgar.dela.cruz`,
   Threads `@pure_atheologist`, Bluesky `@edgarinthemoment`, YouTube `@Daidalos_Zeus` (Truth Social disabled).
2. Queue order after the podcast: (1) IG `@edgar.dela.cruz` once Edgar clears the device approval in his
   1:1 chat, (2) the held Bieber video to Threads `@pure_atheologist`, (3) Rhizome 075–001 across all lanes,
   (4) the new series.
3. Per-video order: X → Facebook → IG pure → IG edgar → Bluesky → YouTube → Threads.
4. Connector first (Buffer, native APIs); if disconnected or blocked → **Chrome manual fallback** on the box.
5. After each post, record `episode, platform, handle, url, ET time, status (posted | not posted | blocked: reason)`
   in the posted/not-posted manifest (`MASTER_TASK_LIST.md` §C) — never mark posted without a URL.
6. Respect daily limits (Bluesky video cap, YouTube cap, Buffer 10-slot plan).

---
## D. App, 4-host mirror sync & Cosmos ledger

1. **Edit** on the box clone `/workspace/bot-repos/latest-in-ai` (single git writer).
2. **Scan** before commit: no emails, phone numbers, tokens or keys (`app.py scan`); `private/` stays ignored.
3. **Ledger**: `python3 ledger/chain_cli.py verify` (must be `VALID`) → `append --actor agent
   --source-type action --sentence "…"` → `verify` again.
4. **Integrity**: regenerate `SHA256SUMS` (`app.py sums`) and check (`app.py check`).
5. **Commit & push** to `origin/main`. If HTTPS lacks credentials, push the same files through the
   GitHub connector, then sync the local clone with `git fetch origin && git merge --ff-only origin/main`
   (or a mixed reset to `origin/main` when the tree content is identical). No force-push, no visibility change.
6. **Hub pointer**: update `GbotAR0/apps/latest-in-ai/` (README, playcard, manifests) to the new SHA; commit only those files.
7. **Mirror**: on Studio, Mini and Air run `git -C ~/Desktop/bot-repos/latest-in-ai fetch origin &&
   git -C … merge --ff-only origin/main`, then `python3 ledger/chain_cli.py verify` and
   `python3 app.py check`. Report SHA, ledger height and status per host; unreachable = *pending*.
8. Append a `mirror_sync` block describing the measured result.

---
## E. Claude / Claude Code — minimal-use ancillary tool (reinstated Dec 3, 2026)

**Policy (Edgar, Dec 3, 2026):** Claude is back on as a *minimal-use ancillary tool*: free plan, extraneous tasks only
(side jobs that don't need Grok/Codex/Cursor), CLI backend through Claude Code, working with Ollama, on Studio, Mini,
Air and the box; the Claude web app is also present on Studio. It is **not** a hunt source (Claude/Anthropic stay
omitted from frontier hunts) and never replaces the Ollama-default rule in `SOP-OllamaDefault.md`.

**Measured install state (Dec 3, 2026, ~4:30 PM ET)** — nothing was installed or changed; all four hosts already had it:
| Host | Claude Code CLI | Ollama | Notes |
|---|---|---|---|
| Box | 2.1.270 | 0.40.19 | models: `qwen2.5:0.5b`, `qwen2.5:1.5b-instruct` |
| Mac Studio | 2.1.319 | 0.40.13 server (client 0.40.19 warning) | `Claude.app` present; many models incl. `llama3.2:3b`, `qwen3-coder:30b` |
| Mac Mini | 2.1.331 | 0.33.0 | `Claude.app` present; `qwen2.5:7b-instruct`; keep >5 GB free (13 GB at check) |
| MacBook Air | 2.1.268 | 0.40.19 | `Claude.app` present; `qwen2.5-coder:7b`, `gemma4:12b`, `qwen3.5:9b` |

**Run Claude Code against local Ollama (no real secret is stored or needed):**
```bash
export ANTHROPIC_BASE_URL=http://127.0.0.1:11434   # pin 127.0.0.1, same as SOP-OllamaDefault
export ANTHROPIC_AUTH_TOKEN=ollama                 # literal placeholder, not a credential
export ANTHROPIC_API_KEY=""                        # keep empty so no real key is picked up
claude --model <installed-ollama-model> -p "<task>"
```
- Ollama serves the Anthropic Messages API at `/v1/messages`; a one-line request answered on the box, Studio and Mini.
  On the Air it timed out at 90 s while the host was under heavy load (load average ~45; `/api/tags` answered), so the
  Air `/v1/messages` check is **pending a re-test**, not confirmed.
- Claude Code sends a ~17k-token prompt: run the Ollama daemon with a context of at least 32k
  (`OLLAMA_CONTEXT_LENGTH=32768`) or the call fails with a 400 "exceeds the available context size" (seen on the box with the 4096 default).
  **Box, 2026-12-04 (measured):** the box has no systemd; the daemon is started by `~/.local/bin/ollama-ensure` (wrapper `ollama-serve`) with persistent env `~/.config/ollama/env` (`OLLAMA_CONTEXT_LENGTH=32768`, `OLLAMA_HOST=127.0.0.1:11434`), hooked from `~/.profile` and `~/.config/autostart/ollama-serve.desktop`. After restart, `qwen2.5:1.5b-instruct` loaded with CONTEXT / `context_length` **32768**. Other hosts are unchanged until measured and applied separately.
- Claude Code may print `unrecognized_model` for local model names; that is a warning, set
  `CLAUDE_CODE_MAX_CONTEXT_TOKENS` to the model's real window if needed.
- Prefer a tool-capable local model (e.g. `qwen3-coder`, `qwen2.5-coder`) for agentic use.

**Rules**
1. Use only for extraneous tasks and keep usage minimal (free plan); Grok/Codex/Cursor remain the primary lanes.
2. Do **not** add Claude/Anthropic sources to `SOURCES.md` §A–§E or to look cards.
3. Never commit Anthropic keys, OAuth tokens, account emails or `~/.claude` contents; never touch `AG_NG_GITHUB_TOKEN`.
4. Sign-in to a Claude account (free plan) is done by Edgar in his own 1:1 chat/device, never by an agent in a group room.
5. Do not auto-update Claude Code or Ollama across hosts without a GbotAR0 apply packet and per-host receipt
   (Studio server/client Ollama skew and Mini Ollama 0.33.0 are noted, not changed).

## Standing Voice Rule — ElevenLabs Creator (Locked 2026-12-03)
- **Standard voice engine (all videos & podcasts moving forward):** Use **ElevenLabs AI** (owner's **Creator** subscription) via Chrome on the box.
- **Voice selection:** Use female or male ElevenLabs voices in **French or English** as specified per project/episode.
- **Auth boundary:** Any ElevenLabs Chrome sign-in happens only in a 1:1 owner chat, never in a group room; zero credentials or emails stored in public repos.
- **App separation:** Podcast execution lives in standalone repo `antigod-notgod-rhizombics-podcast`; `latest-in-ai` stays focused on frontier AI research and model/app updates.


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


## WRITE_FORWARD — Creator account evidence, 2026-12-04 ~00:55 UTC

Creator plan is now **VERIFIED_UI**, based on Edgar's direct observation reported
in this chat of the existing ElevenLabs Chrome `/app/home` profile menu:
**My Workspace; total 131,000 credits; remaining 121,721 credits**. This supersedes
the earlier user-reported plan status above. [Dated evidence](docs/narration-account-observation.20261204T0055Z.json) records
the attribution; this sidecar did not inspect or control the browser. No email,
OAuth URL/token or credential is retained. The credit count is a snapshot only:
**refresh the balance before every future generation**, never reuse it as a live
entitlement. No generation, credit use, upgrade, API call or voice cloning occurred
in the reported sign-in. Existing approved cuts, Chrome ownership and all production
guards remain unchanged. Blank per-production specifications still require a fresh
observation and actual generated audio; this evidence does not complete them.

## Edge Control Room Schematic (Adopted 2026-12-03)
- **Stack (kept):** Cloudflare Workers Free + SQLite Durable Objects + Agents SDK; public read-only status, writes behind `x-edgar-key`; dynamic `/app/{slug}` pages generated from the registry; project lives inside `Edgar's AI Applications/` on every host; deploy order tooling -> domain -> deploy -> secret -> heartbeats -> verify.
- **Durable Object topology mirrors the rhizome:** `HostStatusAgent` per host (studio, mini, air, box); `AppRegistryAgent` main plus optional group facets (`group/01-core-hubs`, `group/gbotar0-apps`, `group/chaucer-apps`, `group/02-independent-bot-apps`, `group/03-extraneous`) so group pages subscribe to their slice only.
- **Registry is the single source of truth:** `build-registry.py` walks the real Studio folders and emits `src/registry.json`; the Worker treats it as authoritative on deploy and on `/api/registry`. AGNG2 entries are name + pointer-only flag; never paths, content, or secrets.
- **Topology view:** `/topology` (or `/rhizome`) renders hosts -> groups -> apps from the existing WebSocket stream; projection only, no new storage.
- **Heartbeats:** every 5 minutes; each host keeps `state/LAST_EDGE.json` (last successful heartbeat) to resume after sleep or network drop without double-claiming jobs; launchd plist on Macs, equivalent systemd unit on the box.
- **Naming hygiene:** lock the public domain to the one actually purchased (prefer `edgaraiapps.com`); keep a single project folder, no second parallel tree.
- **Access (next step, not blocking):** Cloudflare Access (free Zero Trust) in front of `/` and `/topology`; `/api/registry` and `/health` may stay public.
- **UI:** inline HTML + WebSocket in `src/index.ts` for v1; move the static shell to Cloudflare Pages later only if needed, without touching the Durable Object layer.
- **Not for our hosts:** nothing removed from the schematic; Mini keeps its 5 GB free-disk floor and Air stays background-shell-only for heartbeats.
- **Status law:** never claim GREEN or LIVE until the domain purchase is confirmed and all four host heartbeats verify.
- **Latest in AI role:** track Cloudflare Agents SDK / Durable Objects / Workers Free changes from primary sources and feed apply briefs to GbotAR0.
