---
name: resume-chats
description: "Automatically find and resume all T3 Code chats paused or failed by an internet drop, Wi-Fi outage, sleep, server restart, or transient provider error without touching finished, waiting, snoozed, or risky chats. Use whenever Osiris says 'resume chats', 'resume all chats', 'internet is back', 'chats got paused', or invokes /resume-chats."
---

# Resume Chats (Post-Outage Recovery)

Sweep every active T3 Code chat after an internet drop, sleep, restart, or provider hiccup, safely resume only the chats stopped by the outage, and verify each one actually picked back up.

## Hard rules

1. **Zero blind spots, zero duplicate threads.** Scan all unsettled, non-snoozed top-level threads across every project (and any reachable linked machine from `t3_environment_links`). Skip the current thread. Always resume existing threads in place with `t3_thread_send` (`mode: "auto"`). Never launch replacement threads and never directly message child/subagent threads—resume their parent instead.
2. **Read before resuming.** Never send a resume message until you inspect the thread's latest activity with `t3_thread_read(..., view: "activity", limit: 15)`.
3. **Resume only involuntary disruptions.** Auto-resume a chat only when its latest run clearly stopped due to:
   - Network, DNS, or socket drop (`ENOTFOUND`, `ECONNRESET`, `ETIMEDOUT`, `EAI_AGAIN`, `fetch failed`, `network issue`, `socket hang up`, `Can't reach the API server`, `stream disconnected`, `connection closed`).
   - Transient provider/API outage (`500`, `502`, `503`, `504`, `529`, `overloaded`, `upstream error`, `timeout`) or unexpected interruption/server restart.
   - A delegated child task that failed during the outage and stalled or failed the parent.
4. **Never auto-resume these (leave untouched):**
   - Threads already `running`, `starting`, `preparing`, `queued`, or `waiting`.
   - Threads with `waitingForInput: true`, `pendingRequestCount > 0`, or cleanly finished turns waiting on Osiris's reply/approval.
   - Deliberately `snoozed` or `settled` threads.
   - Manually stopped/cancelled threads (Osiris asked it to stop, or `status: "cancelled"` with no outage/error signature).
   - Non-outage failures (auth/login/MCP/credential errors, code bugs, or 2+ repeated identical failures).
   - Turns interrupted mid-way through an uncertain non-idempotent external side effect (sending email/WhatsApp/DM/tweet, publishing, billing, merging a PR, deploying to production, or deleting data) where automatic retry could duplicate an external action—flag those for Osiris instead.
5. **Quota / usage-limit stops (`provider-credit-routing.md`).** Never hammer an exhausted account. Call `orchestrator_capabilities` to see if the same model is available on another allowed account with capacity (and the thread has no explicit model/account lock or risky external action). If so, switch via `t3_thread_configure`, resume once, and report the move. Otherwise leave it paused and report the quota blocker and reset time.
6. **Never pin the runner chat; never settle other chats, merge, deploy, or send external messages (`never-settle-chats.md`).** Only the temporary single-purpose runner chat itself may auto-settle at turn end under Step 6 below.

## Step 1 — Sweep active chats

- Call `t3_thread_list` with `allProjects: true`, `settled: false`, `snoozed: false`, `includeSubagents: false`, `limit: 50`, paging with `cursor` until `nextCursor` is `null`. (If Osiris named a single project, scope to that `projectId`.)
- Call `t3_environment_links`. For any linked environment currently answering, repeat the same `t3_thread_list` pass with its `environmentId`. Note any offline linked environment as skipped.
- Collect candidates to inspect:
  - Every thread with `status` in `["failed", "interrupted", "cancelled"]`.
  - Every thread with `status` in `["completed", "idle"]` updated within the last 6 hours (or the outage window Osiris mentions) where `waitingForInput` is `false`—this catches soft network/provider errors that finished with `status: "completed"`.

## Step 2 — Inspect and classify

Call `t3_thread_read(threadId, view: "activity", limit: 15)` on every candidate (expand truncated error items if needed) and classify each into one bucket:

- **Auto-resume:** Clear outage/disruption and safe to continue.
- **Quota recovery:** Stopped on a usage/credit limit (apply Hard Rule 5).
- **Skip — needs Osiris:** Non-outage error, manual stop, uncertain external side effect, or quota stop with no allowed fallback.
- **Already fine:** Running, cleanly finished, or waiting on Osiris.

If Osiris asked for a **dry run** or **"check only"**, stop here and report the buckets without calling `t3_thread_send`.

## Step 3 — Send tailored, idempotent resumes

For each **Auto-resume** thread, call `t3_thread_send` with `mode: "auto"` and a concise, specific prompt grounded in what you just read:

- Note that connectivity is back after the outage/interruption and name the exact step or error where it stopped.
- Tell the thread to inspect existing files, git state, and already-completed delegated tasks before redoing any step so nothing finished is repeated or duplicated.
- If a delegated child task failed during the outage, tell the parent to re-run only the failed delegate(s) and keep already-saved results from delegates that succeeded.
- Remind it not to duplicate external sends, merges, or deploys, and to finish its original approved task.

**Circuit breaker:** If resuming the first 1–2 threads immediately fails again with a network/DNS error, stop dispatching the remaining batch and tell Osiris connectivity or the provider is still down.

## Step 4 — Verify startup by readback

After dispatching, re-check every resumed thread with `t3_thread_list` and `t3_thread_read(..., view: "activity", limit: 5)`:

- Confirm each thread advanced to a new run (`latestRunId` ordinal incremented) and is `running`, `starting`, `queued`, or cleanly `completed`—not immediately `failed` again.
- If a thread fails immediately on retry, do not loop-retry it; move it to **Left paused for your call** with the exact new error.

## Step 5 — Report back (Chief voice)

Follow `concise-human-output.md` and `always-include-links.md`: short spoken English, no markdown tables, no code blocks, no raw IDs/paths, and every chat named by its verbatim `link` from tool output. Include only non-empty sections:

1. **Resumed and running:** Each thread's verbatim `link`, why it had stopped, and confirmed new run state (plus any account switch).
2. **Left paused for your call:** Each skipped blocker, risky side-effect chat, manual stop, or unrecoverable quota stop with its verbatim `link` and one plain sentence on why it was left alone.
3. **Already fine:** One short sentence with the count of other active chats already running, waiting on Osiris, or cleanly finished.

## Step 6 — Auto-settle only a clean single-purpose runner chat

Osiris granted standing permission to auto-settle the temporary `resume-chats` chat itself (never any other chat) **only** when **all** of these are true:

- This chat is a fresh, unpinned single-purpose recovery chat (`runCount <= 1`, not Chief or an ongoing multi-topic thread) and not a dry run.
- Zero chats were left in **Left paused for your call**, zero retries failed, and the circuit breaker did not trip.
- Every resumed chat passed Step 4 readback as running or cleanly completed (or zero chats needed resuming).
- Check `list_scheduled_tasks` across projects in this environment and confirm zero enabled schedules are bound to this exact thread (`boundThreadId`). If any exist or the check fails, leave the chat open.

When every check passes, call `t3_thread_organize` with `action: "settle"` (omitting `threadId` so it settles at turn end) and note in one short closing phrase that this temporary chat will settle automatically. Otherwise, leave the chat open so Osiris sees what still needs his call.
