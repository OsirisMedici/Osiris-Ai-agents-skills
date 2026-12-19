---
name: vet-pr
description: Run a fast, single-reviewer cross-model sanity check on a branch or PR using three brutal questions (meaningful win, merge risk, complexity vs. gain) and return a Merge, Simplify, or Drop verdict. Trigger on "vet pr", "vet this", "vet with neon", or "worth merging".
---

# Vet PR

Run a fast, independent cross-model reality check on a single branch, diff, or
PR before investing more polish or merging it. Read-only—never edit, merge, or
close automatically.

## 1. Scope and snapshot

Default to the PR named in this thread or the current branch against the base
branch (`main`). Record the exact `headSha` (or note uncommitted changes) plus
any real benchmark, repro, or verification output already produced.

## 2. Pick one cross-model reviewer

Delegate a single read-only review (`delegate_task` with `role: "review"`,
`mode: "async"` in T3 Code) to a **different model family** than the one that
wrote the change, unless the user named a specific model (such as "vet with
neon"):

- Written by GPT / Codex or Claude: delegate to **Gemini 4 Neon**.
- Written by Gemini: delegate to **GPT-6.3 Astra** (or **Claude Fable 5.2** /
  **Claude Opus 5.5** if Codex is unavailable).

Keep the reviewer cold and unbiased:

- Do not share your own verdict, sales pitch, or prior review summary.
- Have the reviewer inspect the real diff, surrounding source/callers, and
  actual test or benchmark proof for the recorded `headSha`. If the changes are
  unpushed and the reviewer runs in an isolated checkout, include the full
  patch (`git diff --binary` plus new files).

## 3. Three required questions

Require blunt, evidence-backed answers to all three questions:

1. **Do these changes have meaningful wins?** Check for real, verified
   performance, UX, or correctness gains backed by proof—not hypothetical gains
   or micro-optimizations.
2. **What are the risks of merging this now?** Name concrete regressions, edge
   cases, blast radius, missing tests, or overlap with recent `main` commits.
   Green CI and bot approvals alone do not mean low risk.
3. **Do these changes introduce more complexity than they are worth?** Weigh new
   abstractions, state, caches, config knobs, and maintenance burden directly
   against the verified win.

## 4. Verdict and report

Force exactly one verdict—no hedging:

- **Merge:** Verified win clearly outweighs risk and complexity; safe as-is.
- **Simplify:** Real win, but the diff carries avoidable complexity or risk;
  state the exact cuts or fixes required.
- **Drop:** Unproven or minor win, unacceptable risk, or complexity costs more
  than the benefit; close the PR or discard the branch.

Keep the handback short:

- **Target:** PR URL (or branch and `headSha`) and reviewer model.
- **1. Win / 2. Risks / 3. Complexity:** 1–3 crisp sentences each citing real
  files or measurements.
- **Verdict:** **Merge**, **Simplify**, or **Drop**, plus the single sharpest
  next action.

Composes cleanly with `full-stop` (vet before finalizing a PR) and serves as a
fast single-PR check before a full three-model `pr-sweep`.
