# SOP — Latest in AI (`GbotL1`)

Standard Operating Procedures. Doctrine: [`MODUS_OPERANDI.md`](MODUS_OPERANDI.md). Times are America/Detroit (ET).
Every real action ends with a ledger append (§D.3) and `verify` = `VALID`.

---
## A. Frontier AI hunts (primary sources only)

**Cadence**
| Routine | When | Mode |
|---|---|---|
| Frontier AI Wednesday look | Wed 4:52 AM ET | full scan (`bin/hunt daily`, ~72h window) |
| Latest in AI app Tuesday search | Tue 4:00 PM ET | app search; edits the Latest in AI Page; rebuilds offline app + zip on the box |
| Weekly deep synthesis | Monday | `bin/hunt weekly` (7-day synthesis) |
| Morning micro-scan | parked | re-enable only if Edgar asks |

**Steps**
1. Pull every source in [`SOURCES.md`](SOURCES.md) §A–§E (OpenAI/Codex, xAI/Grok, Mistral/Vibe, Cursor; Claude omitted).
2. Keep only items with a first-party link; drop rumours, reposts and recaps.
3. Critic pass: classify each item (LAB, HARNESS, SEAM, UPGRADE, HOST, SUBSTITUTE, HOLD), two-line summary, significance 1–5.
4. Gate: hunt ≠ act; no invented GREEN/LIVE; HOLDs intact; Claude dropped.
5. Write the look card (`state/LOOK_CARD.md` in the private pack) and deliver it to Edgar casually.
6. If Edgar approves an apply: build the per-host packet (versions, install commands, fallback pins,
   "never `codex update`") and route it to `GbotAR0`; require a separate receipt per host.
7. If fetches fail: use the manual search checklist, then Chrome on the box.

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
