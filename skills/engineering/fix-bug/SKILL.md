---
name: fix-bug
description: End-to-end bugfix workflow with mandatory permanent regression guardrails. Use for fix-bug, broken behavior, bug, regression, failing test, crash, error, or performance slowdown.
---

# Fix bug

One workflow from bug report to verified PR. Do not skip phases unless explicitly justified.

## 1. Reproduce first

Never guess or edit code before one runnable command reproduces the exact symptom.

- Build a fast, deterministic loop that fails on this specific bug: a failing test, a curl or CLI command, a replayed payload, or a headless Light-mode Playwright script.
- Confirm the loop captures the exact user symptom (error message, wrong output, or timing), not a nearby failure.
- For intermittent bugs, increase the failure rate first (repeat 100x, parallelize, pin clocks or RNG) until it fails reliably.
- Redact secrets as `<REDACTED>` before showing any command, log, or trace.
- If you cannot reproduce the bug, stop, list what you tried, and ask for environment access or a redacted artifact.

## 2. Diagnose root cause

- Minimize the repro by removing inputs and steps one at a time until every remaining part is load-bearing.
- List 3 to 5 falsifiable hypotheses before probing. Format each as: "If X is the cause, changing Y removes the failure."
- Test one variable at a time using a debugger, REPL, or targeted logs prefixed with `[DEBUG-<id>]`. For performance regressions, measure a baseline first and bisect.
- Trace the real cause. Never ship band-aid patches, broad `try/catch` blocks, or suppressed errors.

## 3. Apply a minimal fix

- Run coding, installs, builds, and tests in Ocean (Boat.dev) for app repos (`$boat-dev`).
- Change only what is needed to fix the root cause cleanly.

## 4. Add a permanent regression guardrail (mandatory)

Every bugfix must leave behind a permanent check that fails before the fix and passes after. Pick the strongest guardrail that fits:

- **Regression test.** Add a unit, integration, or Playwright test at the real call-site seam (in `tests/regressions/` or the closest suite) that exercises the minimized repro.
- **Static guardrail.** Add a strict TypeScript type, ESLint rule, or Biome rule that blocks the whole class of bug at compile or lint time.

Verify the red-to-green transition: confirm the new check fails without the fix and passes with it. If no clean seam exists to test the bug, document that architectural gap in the PR.

## 5. Run the deterministic verifier gate

- Re-run the original un-minimized repro loop and confirm the bug no longer appears.
- Run the repo's real verifier (`bun run verify`, typecheck, lint, tests) and confirm exit `0`.
- Remove all `[DEBUG-<id>]` logs and throwaway debug files, then grep to verify none remain.

## 6. Check blast radius, capture proof, and open a PR

- Check neighboring callers, shared state, and downstream flows that the fix could affect. Prove safety by running real code or tests (use `$blast-radius` on risky diffs).
- For UI bugs, run a headless Light-mode browser check (use `$visible-test` only if asked to watch), verify zero console or page errors, and attach before and after Light-mode screenshots.
- Open a concise PR (`$file-pr`) linked to the Linear issue. Include the confirmed root cause, the permanent guardrail added, and the verifier result.
