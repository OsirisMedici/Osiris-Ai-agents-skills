---
name: pr-sweep
description: Rank a set of PRs by win and shipping risk, get an independent review from three model families, merge only unanimous low-risk PRs, and state what each remaining PR needs. Trigger on "pr sweep", "sweep prs", or "rank these prs".
---

# PR Sweep

Rank a set of PRs by win and shipping risk, get an independent review from
three model families, merge only unanimous low-risk PRs, and state what each
remaining PR needs.

## 1. Scope and snapshot

Default to the PRs named or linked in this thread. If none are named, use all
open PRs by the current GitHub user (`@me`) in the current repo. Fetch `origin`
and record each PR's exact `headSha`, checks, unresolved review threads, and
conflicts against current `main`.

If the user asked only to rank the PRs, stop after ranking and do not merge or
close anything.

## 2. Score win and shipping risk separately

Rate every PR on two separate axes: **win** (`high`, `medium`, `low`) and
**shipping risk** (`low`, `medium`, `high`). Do not mix problem severity with
patch risk: a fix for severe data loss can still be low shipping risk, and a
big speedup can still be high risk.

- **Win:** severity of bug prevented, user reach, measured gain, and proof
  strength.
- **Shipping risk:** blast radius, cost of recovery if wrong, test or platform
  gaps, substantive unresolved review threads, conflicts, and overlap with
  other PRs or recent `main` commits.

**Low risk** means you would ship the exact current diff as-is, with no fix,
extra test, or caveat. Green CI and bot approvals alone do not make a PR low
risk.

## 3. Independent panel review

Default panel: **GPT-6.3 Astra**, **Claude Fable 5.2**, and **Gemini 4 Neon**
(or the models the user names). If you are one of them, do your own pass and
delegate the other two in parallel with `delegate_task` (`role: "review"`,
`mode: "async"`). If a required model is unavailable, stop and report it. Do
not substitute models or shrink the panel.

Keep each reviewer independent and read-only:

- Do not show reviewers your ranking or other reviewers' outputs.
- Have each reviewer read the real diffs, relevant source, and any test proof
  for the exact recorded `headSha`s, checking both individual PRs and batch
  overlaps.
- Have each reviewer return per PR: `headSha`, `win`, `risk`, decision
  (`merge`, `hold`, or `close`), short reason, and next step if held or closed.

## 4. Merge unanimous low-risk PRs

Merge a PR only when **every** reviewer agrees on the exact same `headSha` with
`risk: low`, `decision: merge`, and no conditional caveat. Any single objection
or higher risk rating holds the PR.

Right before each merge, verify on that exact `headSha`: open, not draft,
required checks green, no blocking review, and clean against current `main`.
Merge in dependency-safe order with
`gh pr merge <n> --match-head-commit <sha>` using the repo's merge method.
Never use `--admin` unless asked. If a merge touches files shared with another
qualifying PR, re-check that PR against updated `main` before merging it.

## 5. Close obsolete PRs (when authorized)

Close a PR only if the user authorized closing, no reviewer argues to keep it,
and there is a clear verified reason (already superseded on `main`, duplicate,
or fundamentally wrong approach). Never close a PR just for a conflict or
fixable risk. Leave a brief comment with the reason (`leaving-pr-comments`)
before closing.

## 6. Report

Link every PR with its verified GitHub URL. Keep the report short:

- **Merged:** PR link, merge commit, win, and one-line reason all agreed.
- **Closed:** PR link and exact reason (if any).
- **Still open (ranked by win and risk):** PR link, win, risk, where reviewers
  disagreed, and the exact fix, test, or decision needed to make it ready.
