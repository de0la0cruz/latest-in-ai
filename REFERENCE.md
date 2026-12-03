# Latest in AI — Reference

## Role
Tracks primary sources (official blogs, docs, changelogs, papers) from frontier AI labs. Hunting is not acting: shipping a digest needs the owner's approval.

## Pattern
Chaucer / BioLama: each app = instructions + reference + a playable card deck (`PLAY.html`) + machine-readable `TASKS.json`.

## Step catalogue
- `step-01` Morning hunt: Scan the source list for anything new since the last run.
- `step-02` Primary only: Keep items with a primary source link; drop rumours and reposts.
- `step-03` Critic pass: Summarise each item in two lines and rate its significance 1–5.
- `step-04` Search: Answer follow-up questions from the collected sources only.
- `step-05` Ship: Prepare the digest; publish only after the owner approves.

## Data rules
- No credentials, tokens, keys, or personal data in the repository.
- Local configuration lives in git-ignored `config.local.json`.
- Media and private files stay outside git (see `.gitignore`).

## Model
Local Ollama by default at `http://127.0.0.1:11434`; see `SOP-OllamaDefault.md`.

## Versioning
Write-forward commits; a host-side job may auto-commit every five minutes after a secret scan. No force-push.
