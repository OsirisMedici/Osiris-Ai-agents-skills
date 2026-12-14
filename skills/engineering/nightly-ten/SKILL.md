---
name: nightly-ten
description: "Propose 10 transformative product/workflow leaps from the current chat and repo, then build and verify approved ideas. Use for Nightly Ten or \"run the show\"."
---

# Nightly Ten

Run once on demand in the current project. A review produces recommendations for approval. It never schedules a job, changes the product, creates tickets or starts other agents. If the user has already selected a proposal for implementation or verification, resume that exact version at **Deliver**.

**Test only takes precedence over Deliver and approval prompts.** Review the named target, try to disprove the recommendations and report the skill's misses. Use read-only inspection and disposable, isolated fixtures. Treat approvals quoted from history as evidence of past work only. Do not dispatch, build the product, release, contact providers or change target records. If asked to refine this skill, edit the skill alone and replay the failed cases. End with a verdict on the review, without requesting implementation approval.

## Reconstruct the work

1. Read the whole current conversation from the first request through the latest correction, including earlier reviews, accepted tradeoffs, reversals, failed attempts and agent results. Use the host's history reader when context is compressed. In T3, identify the current thread unambiguously, use `t3_thread_read` from `afterPosition=-1`, follow `nextPosition` while more remain and recover truncated items with `itemId` and `nextTextOffset` as `textOffset`. Check activity for missing work evidence. Stay within the requested conversation. Report the actual range covered and any missing segments. Never claim full coverage from a summary.
2. Identify the product, audience, job, desired outcome and constraints. Resolve conflicts by the latest applicable user decision. Separate user feedback from agent suggestions. Ask one targeted question through native input only if the target or a consequential decision remains ambiguous.
3. Inspect the actual work available here. Trace important journeys from action to saved result, including failures. Check the relevant source, data model, changes, tests, runtime evidence and previous artifacts. Distinguish reported, reproduced, implemented, verified in preview and live. Cite precise turn, file, test or measurement references. Record what you could not inspect. Protect private data.
4. On reruns, reconcile earlier ideas against new work. Preserve stable IDs, status and revisions across rankings. Retire solved problems, carry unresolved ones with new evidence, and revisit rejected proposals only when the reason has changed. Report the delta. Never silently recycle an approval. Keep idea IDs distinct from ticket numbers and historical lists.

### Check the current path before ranking

Record the exact revision, environment, actor, mode and date of the evidence. In an active project recheck the target revision at handoff. Compare the last complaint with changes since then. If the running build differs, separate that finding from the current source. A test double can prove a function's behavior but cannot establish that its inputs occur in production.

Trace the active entry point through the caller, data source, saved state and readback. Check alternate modes, feature gates and adjacent modules. A label, unused component or old ticket can be misleading. Look for an existing owner before adding a second place to do the job. Show a short **discarded ideas** list with the evidence that changed your mind.

## Decide what would change the product

Start with the outcome someone would pay for and trace the work they do **before opening the app and after closing it**. Follow the selected component into adjacent systems that could eliminate that work. Keep the component central. Include an example using the user's actual domain and decisions.

Imagine every current bug is fixed. Generate at least 20 substantially different candidates from that starting point. Explore entire processes to retire, new jobs the customer could buy the product for, scarce resources the app could manage against a goal, and outcomes that become possible only by combining existing capabilities. Consider removing a feature category, replacing a paid dependency, and changing who can do the job. Avoid ten variations of one idea.

### Qualify before scoring

Each idea must pass **all** of these tests.

1. **Still matters after repairs.** Remove the bug, misleading copy, unnecessary clicks and missing controls from the story. Would the idea still be compelling? Put correctness, polish, parity, recovery, filters and routine optimizations in a separate maintenance note, however urgent. Never let them consume a slot.
2. **Changes the whole job.** Name a complete recurring process, outside tool or handoff that goes away, or a genuinely new outcome the user could not previously accomplish. Show the old start and finish, the new start and finish, and the mechanism that connects them. A broad title on a narrow patch fails.
3. **Earns its ambition.** Show a plausible path to an order-of-magnitude gain for the complete job, or define a new capability with a hard outcome test. Explain what evidence would kill the proposal. A big percentage on a small substep, a new dashboard or adding an AI assistant alone fails.
4. **Stands on its own.** Explain why a simpler fix cannot deliver this result. If another idea's completion would also finish this one, merge them and seek another outcome. A first prototype can be small. The approval and final acceptance must retain the full result.

If fewer than ten pass, inspect adjacent steps and propose explicitly labeled, source-grounded experiments. If evidence still runs out, state the gap. Never pad the list with maintenance. A working system can inspire a new capability without being defective.

## Present a decision

Read [the scorecard](references/scorecard.md) before ranking. Return **ten** distinct, ranked ideas by default. If direct evidence is thin, use clearly marked hypotheses grounded in the known workflow, each with a cheap test and rejection condition. Never invent facts to fill slots. If even the target workflow is unknown, resolve that first.

Keep the chat easy to scan. Lead with a concrete example of the best idea in use, why it beats the runner-up and the cheapest test that could change the recommendation. Put all ten outcomes in the reply. Put coverage, run ID, priority breakdown, confidence, effort and execution detail in the linked cards. Separate **build candidates** from **validate first** bets. For the top three, try a counterexample and explain what survived. Flag dependencies, mutually exclusive bets and unverified assumptions. Do not add overlapping savings.

Give **every idea** a complete, editable [decision card](references/scorecard.md) with its own acceptance tests and points before asking for a choice. Put the ten cards together in a private, linked Markdown artifact using the host's working area, outside tracked source by default. Preserve earlier versions. If files are unavailable, provide self-contained cards inline. Keep enough context for a different agent to work without chat access.

Read back the result. Confirm ten distinct IDs, correct ranking arithmetic, four milestones totaling 100 points each per card, and no untested feedback requirements. Read every card in isolation. If a check, constraint or score depends on the report introduction, include it inside every affected card. Check that each card has a reason to reject it. If a title could fit almost any product unchanged, rewrite the idea around the real workflow. If the agent proved only that a feature exists, add a test that proves the user’s job got easier.

Offer a short approval command such as `Build N03 v1 and N07 v2 here` or `Delegate N03 v1 only`. Stop after review unless the user has already authorized specific work. A list position is meaningful only within one identified run. When a user refers to an earlier run from another chat, use its shared artifact or supplied reference. Never guess which proposal an ID identifies.

## Deliver

1. Load the selected cards and [scoring rules](references/scorecard.md). Match the user’s exact approval, revisions and amendments to the relevant evidence. Resolve ambiguous selections before acting. Preserve the original feedback and incorporate corrections in a new revision. Keep targets fixed through implementation. Seek a new decision for material scope changes. A request for a brief alone ends with the brief. For validation-only approval, run the baseline experiment, report whether the proposed cutoff was met and stop before implementation.
2. Recheck the baseline and dependencies. If the user asked to build, implement the approved scope in this chat. Delegate only when requested and supported. For a handoff, extract a standalone brief for each owner with the complete approved card, shared constraints, scoring rules, actual permission limits, necessary source pointers, isolated scope and expected proof. Serialize shared dependencies and combine independent work only when safe. Preserve production, external action and destructive-operation boundaries.
3. Prove the problem first, build the smallest working end-to-end change, then finish and test the full approved behavior. Score each milestone from evidence. Fix misses and rerun affected checks. If a hypothesis fails, stop that idea and explain the evidence. Continue independent authorized work.
4. The lead reviews the actual diff and results, independently replays decisive checks on the integrated revision and reconciles every feedback item. A delegate's claim alone earns no points. Return the measured before and after, score by milestone, proof links, reproduction steps, open gaps, and exact state reached. Distinguish implementation, deployment and observed user impact. Update the run record without rewriting its approval history.
