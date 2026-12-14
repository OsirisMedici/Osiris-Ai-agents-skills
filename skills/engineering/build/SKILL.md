---
name: build
description: End-to-end feature workflow from scope check through Ocean build, deterministic verification, adversarial review, PR, and cleanup. Use for build, new feature, implement, or ship feature.
---

# Build

One workflow from feature request to verified PR and cleanup. Follow every step in order unless a step genuinely does not apply.

## Hard rule

Once Osiris approves the scope or asks to build, run end-to-end without pausing mid-flight. Stop only when the work is verified and handed off, or when a genuine user decision, missing access, or hard blocker requires input. Never settle, archive, or snooze the chat unless asked.

## 1. Scope check

- Small, clear feature. Confirm the target repo, branch, and Linear issue, then move straight to a working vertical slice.
- Big new feature, architectural change, redesign, or "talk to me first". Run a quick `$grill-me` alignment pass with 3 to 5 sharp questions before writing code.
- Keep scope tight. Defer unrelated refactors or follow-ups to separate Linear issues.

## 2. Build in Ocean (Boat.dev)

- Run all coding, package installs, builds, and tests inside an Ocean sandbox (`$boat-dev`), never on the Mac or VPS.
- Use Bun for JS/TS projects. Default to Rust for new engines or reusable core logic while preserving existing working interfaces.
- Implement one clean vertical slice first, verify it works, and keep the diff focused on the requested behavior.

### Own-Files Contract (when using subagents)

- Give every subagent an explicit **owned-files list** (or an isolated worktree or arena folder) before it starts.
- A subagent MUST NOT edit any file outside its owned list; only the coordinator updates shared files (`package.json`, router, shared types, global styles) after subagents report back.
- Every subagent runs the relevant check on its slice before handing back.

## 3. Run the deterministic verifier gate

- Run the repo's real verifier (`bun run verify`, or its typecheck, lint, test, and build checks) and confirm it exits `0`.
- For UI or web work, run a headless Light-mode check using the persistent `Default` browser profile (use `$visible-test` only if Osiris explicitly asks to watch). Confirm zero console or page errors and save Light-mode proof screenshots.
- AI self-ratings alone are never valid proof. Fix every failure caused by your change before moving on.

## 4. Run a fresh adversarial review

- Run `$interrogate` so a fresh review catches blind spots, edge cases, and regressions before you open the PR.
- Also run `$blast-radius` when changing shared logic, core state, auth, migrations, or cross-cutting interfaces.
- Address valid findings, then re-run the deterministic verifier gate so the final head commit exits `0`.

## 5. Ship and clean up

- Open a real PR (`$file-pr`) linked to the Linear issue. Attach Light-mode proof screenshots for any UI or visual change.
- Babysit CI and review bots (`$babysit-pr`) until required checks are green and real review comments are resolved.
- Deploy to production (`$ship-live`) only if Osiris explicitly asked for or approved a live deploy.
- Confirm your branch is pushed and receipts are saved, then tear down the disposable Ocean sandbox and remove any temporary Tailscale preview port or tunnel created for this task. Never stop another chat's sandbox.

## Handoff

Report the PR link, Linear issue, exact verifier command and exit result, Light-mode proof screenshots (when applicable), review outcome, and cleanup status in plain language under 3 minutes to read.
