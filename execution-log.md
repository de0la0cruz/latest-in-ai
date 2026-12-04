

### 2026-12-03T16:44:49-05:00 — run.exe play 
- app: latest-in-ai | model: qwen2.5:7b-instruct | host: http://127.0.0.1:11434 | status: OK | secs: 19.8

> 1. **Open `PLAY.html` in a browser**:
>    - Access the `PLAY.html` file located in the root directory of the `latest-in-ai` app.
>    - The file is designed to work offline and will walk you through the steps of the app's sequence.
> 
> 2. **Morning hunt**:
>    - **Gate**: Scan the source list for anything new since the last run.
>    - **Stop-condition**: Identify all items with primary source links and mark rumours and reposts for exclusion.
> 
> 3. **Primary only**:
>    - **Gate**: Keep items with primary source links; drop rumours and reposts.
>    - **Stop-condition**: Verify that only items with primary source links are retained.
> 
> 4. **Critic pass**:
>    - **Gate**: Summarise each item in two lines and rate its significance 1–5.
>    - **Stop-condition**: Ensure each item has a summary of two lines and a significance rating.
> 
> 5. **Search**:
>    - **Gate**: Answer follow-up questions from the collected sources only.
>    - **Stop-condition**: Ensure all questions from the sources are answered.
> 
> 6. **Ship**:
>    - **Gate**: Prepare the digest; publish only after the owner approves.
>    - **Stop-condition**: Finalise the digest and await explicit owner approval before publication.
> 
> 7. **Verification by read-back**:
>    - **Read-back evidence**: The steps performed should be consistent with the sequence in `PLAY.html`.
>    - Ensure all items processed are in the final state as per the `step-05` (Ship) phase.
> 
> 8. **Logging and file forwarding**:
>    - Append the steps and outcomes to the app's logs and file the evidence for future reference.
>    - The logs and evidence should be written forward only, without deletions or overwrites.
