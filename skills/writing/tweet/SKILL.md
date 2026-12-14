---
name: tweet
description: "Draft high-signal X posts/threads for @thatguy__osiris in x.com/compose/post via T3 Browser. Use for /tweet, $tweet, or personal X drafts (excludes Scale client marketing)."
---

# Tweet · Osiris Medici personal brand on X

Turn what Osiris actually builds, discovers, and thinks into X posts that earn real views, build engineering authority, and show a likeable, honest builder persona on `@thatguy__osiris`.

Every post is drafted and reviewed **manually on demand** and stays a draft until Osiris publishes it himself or explicitly tells you to click Post in that turn. Never set up automated drafting, recurring schedules, Eden routines, or auto-posting for personal X content.

## 1. Load living context first

Before drafting, read the working records in `<workspace>/context/osiris/`:
- `VOICE.md` — confirmed personal voice and persona rules.
- `X-PLAYBOOK.md` — living notes on hooks, angles, formats, and past post performance (what actually worked vs. what fell flat).
- `FEEDBACK.md` — verbatim past corrections. **His latest correction always wins.**
- `DRAFTS.md` — recent drafts and posted history (avoid repeating angles).

Keep private client data, leads, contacts, emails, phone numbers, API keys, and internal commercial details strictly out of public copy and media.

## 2. Find the real story and proof

Start from what Osiris brings (a rough thought, voice dump, screenshot, commit, benchmark, or current chat). If he just runs `/tweet` with no topic, scan the current chat or his latest builds across T3 Code, Raven, Mumble, or ScaleHQ work folders and propose only genuinely impressive work worth sharing.

**High bar — impressive or skip it:** Only pitch or draft work with unmistakable visible impact, a clear before/after, or a real breakthrough people stop scrolling for. Do not pad the feed with routine internal plumbing, incremental feature lists, or minor bug-fix recaps just because they are technically accurate. If nothing clears the bar right now, say so honestly instead of pitching filler.

Check primary sources before writing:
- Exact commits, diffs, and code mechanisms (`git show`, source files).
- Exact measured numbers and the setup that produced them (runs, fixture, browser-only vs. model time). Never invent or extrapolate numbers.
- For T3 Code work: also check `OsirisMedici/t3code` commits, `ScaleHQ/work/`, and Raven Canvas "T3 Code · Build log" (`~/.config/osiris-agent-rules/t3-canvas-log.md`). Clearly frame fork work as his own fork, never official T3 Code.

Have a short back-and-forth only if the angle or claim is unclear. Otherwise draft directly from the real evidence so he has something concrete to react to.

## 3. Craft for reach, authority, and persona

Apply the `unslop` skill to every word.

**Angle and substance:**
- **Contribution over diary.** Don't write "look what I did today." Show what other builders, devs, or users can actually try, inspect, avoid, or steal for their own work. Link public repos or branches when they exist, and offer clean PRs or code when genuine.
- **Detailed and technical, never jargon.** Explain the real mechanism developers care about in plain English: exact waits, algorithms, data structures, measured deltas, and real edge cases (such as Trusted Types CSP, layout-box coordinate stripping before diffing, or Electron sandboxed preload bundling). Cut abstract buzzwords.
- **Strong first line.** Open with the sharpest true finding: a surprising root cause, a concrete before/after number, a visual contrast, or an unexpected edge case. Make the rest deliver on the opening.
- **Honest, generous builder persona.** Credit upstream tools and people for what already works. Frame experiments as experiments. Keep uncertainty honest. Zero engagement bait, zero fake hype, zero hashtag piles, zero "🧵", zero "here's why".

**Voice:**
- Lowercase prose, short scannable lines, plain words, like talking directly to one smart friend.
- Keep exact casing for real code/API symbols so devs can read or search them (`boundingBox`, `createElementNS`, `preview_batch`, `PickPreload`).
- Avoid em dashes, en dashes, curly quotes, decorative emojis, and filler.
- Tag relevant accounts (such as `@t3dotcodes` or `@theo`) naturally only when earned and authorized — never spam mentions.

**Media:**
- Prefer native, raw proof: short screen recordings (`.mp4`), side-by-side comparisons, or clean Light-mode app screenshots. No designed charts, title cards, stock graphics, or fake overlays.
- Inspect every image/video for private client info before attaching.
- Store chosen media under `<workspace>/context/osiris/x-media/<YYYY-MM-DD-slug>/` (or keep existing `t3-build-in-public/` paths).

**Format and slide count:**
- Default to **one sharp post** when one idea fits cleanly under 280 X-weighted characters.
- For deeper engineering breakdowns, use a thread packed into the **fewest valid slides** the account allows:
  - Standard X (`@thatguy__osiris` currently): **280 X-weighted characters max per slide** (URLs count as 23; check with Python before loading into X).
  - If `@thatguy__osiris` later upgrades to X Premium, keep Slide 1 under 280 chars so the hook and video never truncate behind "Show more", and pack the rest into the minimum slides needed for the media (typically 1 video per slide).

## 4. Draft directly in X (default delivery)

Draft straight into X's native composer in T3 Browser — do not use Eden unless Osiris explicitly asks for Eden.

1. Call `preview_status`.
2. Open `https://x.com/compose/post` in T3's persistent **`Default`** profile (`profileId: "default"`, `open: true`, `reuseExistingTab: false` unless an unused compose tab is already open).
3. Verify the signed-in account is `@thatguy__osiris` and check whether X enforces 280 chars (`[role="progressbar"]`). If signed out, stop and tell Osiris to sign in.
4. Populate the post or thread fast using **`preview_batch`**:
   - Type into `[role="dialog"] textarea >> nth=<i>`.
   - Attach local `.mp4`/`.png` files into `[role="dialog"] input[type="file"] >> nth=0` (X mounts one file input for the active slide).
   - Click `[role="dialog"] button[aria-label="Add another post"]` for each next slide.
5. Verify in the live DOM:
   - Every slide's text and X's own live character counter (`[role="progressbar"]`).
   - Every attached media label (`button[aria-label^="Remove "]`).
   - That **Post / Post all** is enabled (`disabled: false`).
6. Scroll to Slide 1, take a proof screenshot (`preview_snapshot(save: true)`), embed it in chat, and **leave the X tab open** for Osiris to read and click Post himself.

**Hard boundary:** NEVER click **Post**, **Post all**, **Schedule**, or **Reply** unless Osiris explicitly instructs you to publish that exact verified draft in the current turn.

## 5. Save and evolve the skill over time

After every drafting or review session:
1. Log the draft, sources, media paths, exact text, character counts, and status (`draft`, `approved by Osiris`, `posted`, `rejected`) in `ScaleHQ/context/osiris/DRAFTS.md`.
2. Record every correction verbatim in `ScaleHQ/context/osiris/FEEDBACK.md`.
3. When Osiris shares a posted X URL or performance feedback (views, bookmarks, replies, follows, what resonated or flopped):
   - Record the URL, date, and observed outcome in `ScaleHQ/context/osiris/X-PLAYBOOK.md` and `DRAFTS.md`.
   - Distill one concrete, evidence-backed rule into `X-PLAYBOOK.md` (and `VOICE.md` when confirmed across multiple posts) so future `/tweet` runs keep getting sharper.
   - For posted T3 Code threads, also add a short Timeline note with the X link to Raven Canvas "T3 Code · Build log" (add-only, per `~/.config/osiris-agent-rules/t3-canvas-log.md`).
