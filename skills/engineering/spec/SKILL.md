---
name: spec
description: Turn a rough idea or voice note into a sharp 4-Line Kickoff Card before coding. Use for spec, kickoff, turn this into a spec, 4-line kickoff, or structure this idea.
---

# Spec (Voice-to-4-Line-Kickoff)

Turn a messy idea or dictated voice note into a crisp kickoff brief Osiris can approve with `"go"`.

## Hard gate

Do **not** edit files, run builds, spin up sandboxes, or launch a new thread until Osiris replies `"go"` or `"new chat"`. At most, do a fast read-only check (e.g. `package.json`, `Cargo.toml`, or the named file) so the verifier command and guardrails are real.

## Output format

Reply with **only** the 4-Line Kickoff Card plus the closing prompt line (plain human language, max 10 lines total, zero preamble):

```markdown
1. **Delusional Goal:** <Sharp, ambitious, measurable target — not a timid patch.>
2. **Reference & Don't-Touch:** <Concrete visual/product precedent (e.g. Linear, Light mode) + explicit guardrails of what not to break.>
3. **The Hose Test (Verifier):** <Exact deterministic check (`bun run verify`, benchmark script, Playwright Light-mode flow, or CLI assertion) that proves it worked.>
4. **Execution Mode:** <Either "Start with `$grill-me` (3–5 questions)" for big/ambiguous work, OR "Execute end-to-end autonomously until verifier exits `0`, then show proof.">

Reply "go" to run this (or tell me what to tweak), or say "new chat" to launch it in a fresh thread.
```

## Card rules

- **Raise the bar, keep the intent:** Sharpen vague ideas into a concrete, measurable outcome without inventing unrelated scope.
- **Name a real verifier:** Prefer the repo's exact test/verify command, benchmark, CLI assertion, or headless Playwright Light-mode flow over vague checks. For UI work, require Light-mode proof screenshots and zero console/page errors.
- **Choose one Execution Mode:** Pick `$grill-me` (3–5 questions) for big new features, UI redesigns, risky migrations, or ambiguous specs. Pick autonomous end-to-end execution for clear, well-scoped features or fixes.
- **Stay tight:** Max 10 lines total for the entire reply. Plain English, zero filler or AI buzzwords.

## After Osiris replies

- **`"go"` (or explicit approval):** Execute immediately per the chosen Execution Mode — either run `$grill-me` first or build end-to-end (in Ocean via `$boat-dev` / `$build` when applicable) until the named verifier exits `0` and proof is shown.
- **`"new chat"`:** Launch a fresh T3 Code thread via `t3_thread_launch` (`tool_search` + `tool_call` if deferred) with a short specific `title` and the approved 4-Line Kickoff Card plus `"Execute this approved spec now."` as `message`. Omit `projectId`, `modelSelection`, `runtimeMode`, `interactionMode`, and `workspaceStrategy` unless Osiris asked to change them. Reply with the verbatim clickable `link`. If `t3_thread_launch` is unavailable, output the ready-to-paste kickoff block. Never auto-settle the current thread.
- **Tweaks:** Update the 4-Line Kickoff Card in place and repeat the closing approval line without coding yet.
