---
name: ship-to-95
description: Benchmark delivered work against top professional apps (like Linear, Notion, Stripe, or Vercel) across 4 to 5 concrete dimensions scored out of 100, loop on fixes until every dimension reaches at least 95/100 with real browser/test proof, then file a clean PR. Use when the user asks to rate and iterate to 95/100, run a Linear/Notion benchmark loop, or keep polishing until ready for a PR.
---

# Ship to 95

Benchmark the current deliverable against world-class reference apps, close every real gap until every benchmark reaches at least **95 / 100** with verified evidence, and file a clean PR.

Keep every reply concise and human-readable in 3 minutes or less.

## 1. Establish the benchmark

Pick 4 or 5 concrete benchmarks that fit the task (or use the user's named ones) and choose the matching reference apps (default: Linear, Notion, Stripe, Vercel). For a full-stack web feature, default to these five, each scored out of 100:

1. **Visual craft & responsive polish** (spacing, typography, contrast, light/dark parity, zero clipping or overflow at `1024px`–`1280px` laptop widths).
2. **Information architecture & clarity** (clean grouping, zero duplicated controls or dead surfaces, clear hierarchy).
3. **Interaction speed & ergonomics** (minimal clicks for common tasks, inline/optimistic edits where natural, safe save/reload persistence).
4. **Backend, API & data efficiency** (minimal request counts, no duplicate waterfalls, server-side pagination/filtering, strict auth/RLS isolation).
5. **Frontend performance, code health & ship readiness** (modular files, dead code removed, clean build, passing unit + integration tests).

## 2. Inspect and score honestly (out of 100)

Never guess scores from code alone. Measure the live artifact first:

- **UI & layout:** Open the compiled app in a live browser preview. Check desktop and laptop widths (`~1024px–1280px`), light and dark mode, horizontal overflow (`scrollWidth - clientWidth`), and saved screenshots.
- **API & runtime:** Inspect live network calls (`performance.getEntriesByType('resource')`), duplicate fetches, and backend query/pagination behavior.
- **Tests & build:** Run focused DOM/unit tests, integration/DB tests, typecheck, and the production build.

Score each benchmark out of 100 (and average them for the overall `/ 100` score). Withhold points for anything unverified or visibly rough. Reserve **95+** for work that genuinely holds up beside the reference apps with zero clipping, zero redundant API waterfalls, clean modularity, and passing live verification.

## 3. Loop until every benchmark hits >= 95 / 100

While any benchmark is below 95 / 100:

1. Rank the highest-impact gaps blocking 95+ across all benchmarks.
2. Fix them in focused batches (UI/layout fixes, workflow simplification, API deduplication/SQL filtering, module splits, test coverage).
3. Rebuild, re-run every relevant test suite, and re-measure in the live browser (verify `0px` overflow, lower API call counts, live persistence, and updated screenshots).
4. Re-score every benchmark honestly from the new measurements. Never inflate a score to exit early.

Completion criterion for the loop: **every benchmark is >= 95 / 100**, backed by live measurements, passing tests, and visually inspected screenshots.

## 4. File the PR

Once all benchmarks pass >= 95 / 100:

1. Rebase cleanly onto the latest base branch (`origin/main`) and resolve any conflicts without dropping upstream changes.
2. Push the branch and open a real (non-draft) PR following the `file-pr` skill guidelines (plain problem/solution summary, verified test receipt, embedded proof screenshots for UI changes, no secrets).
3. Share the PR link with the user.

## 5. Report concisely (<= 3-minute read)

Present:
- Final benchmark table (before vs. after, each `/ 100`, plus overall `/ 100`).
- Short list of what changed to close the gaps.
- PR link, live preview link (if kept running), and 2–3 key proof screenshots.
