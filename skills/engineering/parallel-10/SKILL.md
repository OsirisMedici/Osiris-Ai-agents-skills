---
name: parallel-10
description: "Coordinate 10 focused subagents in waves on one Ocean machine after a verified spec and verifier exist. Use ONLY when Osiris explicitly invokes $parallel-10."
---

# Parallel 10

Keep the current chat as the only conversation. Use the host's native subagents under it. Never launch sidebar chats, top-level threads, or a second coordinator. A request to run this skill asks for ten subagents plus the lead (honor a different count or scope if specified). Follow host limits and delegation rules.

## Pre-Flight Gate: Trust First, Then Parallel

**Refuse to fan out until all 3 exist:**

1. **(a) Verified reference slice or written spec** — An approved `$spec` / `$grill-me` doc or one working, verified reference slice. Never fan out from a vague one-liner.
2. **(b) Deterministic verifier command** — A runnable pass/fail command (`bun run verify`, typecheck/lint/test suite, or explicit verification script) that every wave must pass with exit `0`.
3. **(c) Strict non-overlapping file/module ownership** — Every subagent gets an explicit allow-list of files/modules it owns and is strictly forbidden from editing anything outside it, preventing merge conflicts. Reserve shared files, lockfiles, migrations, and integration glue for the lead.

**If any of (a), (b), or (c) is missing:** STOP. Build and verify that 1 reference slice + deterministic verifier (and lock the ownership map) first. Only after it passes with exit `0`, spawn the parallel waves.

## Set up once

- Inspect current state, active work, constraints, and ownership before splitting work. Preserve unfinished changes.
- For development, use the installed Boat skill and Ocean rules. Reuse one verified machine for the whole run. Confirm its identity, project path, source revision, remaining lifetime, available CPU, memory, and disk. Keep GitHub credentials and pushes with the controller. Never point a worker at another project's machine. Non-coding tasks use their authorized sources and tools.
- Identify the shortest real user journey that proves success. Divide work into ten useful, independently verifiable outcomes favoring the top user bottlenecks. Keep the task bounded — no invented features or filler slots.
- Once the Pre-Flight Gate passes and scope/authorization are clear, tell the user the team plan (including the verifier command and concurrency limit) and start without extra confirmation.

## Dispatch and refill

Track one row per assignment with outcome, owned files/sources allow-list, dependencies, agent handle, state, and evidence. Keep the record in context or a small private run note for restart recovery.

1. Discover actual subagent capacity (count the lead if it occupies a slot). With four total slots, start three workers and refill promptly as each finishes until all ten have run. Never claim ten simultaneous workers when some are queued.
2. Give each worker a short self-contained brief: exact target and baseline, explicit owned-file allow-list (and prohibition on touching any other file), interface names and units, permitted commands/sources, the deterministic verifier / acceptance check, and required evidence. Exclude secrets and unrelated history. No spawning more agents, publishing, deploying, messaging, destructive cleanup, or independent environment changes.
3. Use disjoint writes in the same checkout when safe; if isolation is needed, use the host's supported isolation on the same machine. Reserve shared integration, dependencies, lockfiles, migrations, and the final build for the lead. Bound heavy jobs on small Linux machines with a run-specific lock (`flock -w 300 /tmp/<run>.lock <command>`). Keep lightweight work concurrent.
4. Work on shared interfaces and integration while workers run. Collect results via the supported completion/wait mechanism without polling loops. On a slot-limit error, keep the assignment queued. After interruption, reconcile handles, files, and tests before resuming. If the host lacks subagents, state the limitation and run feasible work locally — never silently substitute sidebar chats or another provider.

## Deliver one result

Review every returned change against the baseline and ownership map: reject or reconcile any out-of-bounds edits, missing wiring, or conflicting assumptions. Every wave and the final integrated state must pass the deterministic verifier with exit `0`. For UI, verify the primary path in Light mode (including narrow viewports and persistence) and attach real proof images plus the verified private preview when applicable.

Report actual worker counts, integrated outcomes, exact verifier command + exit `0` result, and meaningful limitations. Distinguish local checks, pushed changes, CI, and live release. Only perform already-authorized external actions, and keep all handoff and follow-up in this chat.
