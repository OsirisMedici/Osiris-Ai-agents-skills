---
name: handoff
description: Compact a long or noisy thread into a tight 1-page brief and launch a fresh T3 Code chat in one click. Use for handoff, fresh chat, new chat, context full, or desk full.
---

# Handoff

Move active work into a clean, fresh chat without losing verified state or making the user copy-paste.

## Step 1: Write a 1-page handoff brief (max ~250 words)

Compact the current thread into these exact five sections:

```markdown
## Goal
<1 sentence stating the target outcome>

## Verified Done
- <Only items that actually passed a real verifier or shipped>

## Exact Workspace State
- Repo / Branch / Worktree: <repo, branch, worktree path if any>
- Key files: <exact paths>
- Open PR / Linear / links: <URLs or IDs>

## Open Decisions / Blockers
- <Concise items, or "None">

## Exact Next Step
- <Immediate next action>
- Verifier: `<exact command that proves it works>`
- Suggested skills: <optional `$skill` names>
```

Rules for the brief:
- If the user passed arguments or a focus note, tailor the brief to that focus.
- Reference existing specs, plans, commits, diffs, PRs, and issues by path or URL — do not duplicate them.
- Redact secrets, tokens, passwords, and PII as `<REDACTED>`.

## Step 2: 1-click fresh-chat launch in T3 Code

Check whether `t3_thread_launch` is available (load via `tool_search` + `tool_call` if deferred) **and** the user asked to continue in a fresh chat (including invoking `$handoff`, confirming a context-rot nudge, or asking for a fresh/new chat):

- **If yes (launch directly):** Call `t3_thread_launch` with:
  - `title`: short, specific title for the continuation.
  - `message`: the exact handoff brief from Step 1.
  - Omit `projectId`, `modelSelection`, `runtimeMode`, and `interactionMode` to inherit the current thread's project, model, and modes (unless the user asked to change them).
  - Workspace handling per T3 rules:
    - Omit `workspaceStrategy` to continue in the project root checkout.
    - If this thread is working in a specific project worktree and the next step belongs there, pass `workspaceStrategy: { type: "existing_worktree", worktreePath: "<path>" }`.
    - Only pass `workspaceStrategy: { type: "worktree", ... }` if the user asks for a new worktree (`baseRef: "origin/<default>"` with `startFromOrigin: true` for independent work; local base with `startFromOrigin: false` for unpublished/stacked commits; never create shell worktrees or put checkout setup in `message`).
  - Reply with the launched thread's **verbatim clickable `link`** from `t3_thread_launch` (never just a plain title or bare ID) and a 1–2 line summary of what carried over.
- **If no** (`t3_thread_launch` is unavailable, or the user explicitly asked for a summary only without opening a new chat):
  - Output the clean handoff brief directly so it is ready to paste. Do not write temp files unless asked.

## Hard rule: Never settle the old thread

- **NEVER** call `t3_thread_organize` (`settle`, `archive`, or `snooze`) on the current thread automatically.
- Leave the old thread active and untouched unless the user explicitly asks to settle or archive it in their current message.
