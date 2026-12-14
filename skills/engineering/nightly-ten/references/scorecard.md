# From feedback to acceptance

## Priority before approval

Apply the four qualification tests in SKILL.md **before** assigning points. A bug can be urgent and still be ineligible. If a gate fails, record a short reason outside the ten. Do not award a low score and keep it on the list.

Rank qualifying opportunities by **potential if the hypothesis is true**. Use the same anchors throughout. Explain each input. This score guides discussion. It cannot establish quality, demand, revenue or a measured speedup.

| Input | Points | Anchors |
| --- | --- | --- |
| Change to the user's job | 30 / 40 / 50 | Retires a whole external handoff / replaces a complete recurring process / enables a new business or customer outcome |
| Scale of the proposed use | 10 / 20 / 30 | Specialized occasion / repeats for a core team or customer / multiplies across roles, accounts or many concurrent jobs |
| Fit to this product | 10 / 15 / 20 | One reusable capability / two complementary capabilities / three or more working together in a way a simpler alternative cannot match |

Sum to 100. Break ties by fit to the user's stated objective, then by the cheaper decisive experiment. Keep effort and evidence **outside the score**. For each idea identify the hardest assumption, assess confidence (observed, inferred or speculative), size the effort with a reason and explain the next decision. A reproducible defect cannot buy priority points. An imaginative proposal earns no evidence credit just for being ambitious.

Use **validate first** when demand, feasibility, benefit or reach depends on an untested assumption. Specify an inexpensive trial, cutoff and stop condition. A **build candidate** needs demonstrated demand and a credible path to the outcome. Validation approval covers the trial alone. Retire a falsified idea. Preserve the approved version and original scoring on historical cards.

## One card per idea

Fill in the following fields. Each card must work when copied alone. Keep all 100 points of each milestone inside that card, including repeated safeguards. Use a unique project and run key, permanent idea ID and numbered revision. Keep priority rank separate. Record who approved which revision and with what limits only when approval exists.

> **Identity and decision** — Project, run, ID, revision, title, proposed / approved / in progress / blocked / verified / rejected, priority breakdown, effort and reason.
> **User and evidence** — Actor, job, relevant original feedback with short source pointers, latest corrections, actual state, suspected cause, uncertainty and counterevidence.
> **Change and payoff** — What still matters if every defect disappears, what whole job vanishes or becomes possible, current journey → new journey, baseline → proposed threshold, units, dataset, measurement procedure, why this matters now. If unknown, say so and specify how to measure it. Give a falsifier.
> **Scope** — Entry point, source revision, first working slice, dependencies, exclusions, simpler alternative and tradeoff, data and permission boundaries, rollback. Include what must keep working.
> **Acceptance** — Expand the four rows below into idea-specific checks. Assign each feedback requirement an ID and map it to checks. Provide setup, action, expected observable result, points, required proof and any hard veto. Specify a comparable professional reference or existing product standard for each relevant quality dimension.
> **Handoff and return** — Give a paste-ready instruction covering this card only. Include execution authority, where to work, tests to run and what to return. Leave delivery scores unassessed until execution. Append measured results, revision, evidence links, failed or missing tests and next action as work proceeds.

For speed claims, use equivalent starting states, data sizes and end points. Include the time spent on retries and corrections. A faster wrong result fails. Compare the same complete job before and after, report the trial count, median and failures, and label component timings separately. For rare but consequential errors, prefer a counted failure rate over a speculative time saving.

## Delivery after approval

Use four milestone scores out of 100. Within each, allocate 100 points across concrete binary checks **before** implementation. Give important checks meaningful weight. Label essential checks **required**. Limit optional checks to five points combined per milestone so skipping them cannot block acceptance. Use explicit pass counts and fixed denominators for repeated trials. A missing result, a partial pass or stale evidence earns zero for that check. Do not redistribute points or weaken goals after seeing results.

| Milestone | What to demonstrate | Share of total |
| --- | --- | --- |
| M1 Problem and baseline | Reproduce the existing job or workaround, capture a baseline, test demand and define a stop condition | 15% |
| M2 Working outcome | Complete the approved journey end to end, including the saved or downstream result and every feedback constraint | 35% |
| M3 Safety and recovery | Exercise the relevant failure, permissions, compatibility, data preservation and recovery paths | 25% |
| M4 Measured benefit | Repeat the same benchmark, meet the target, verify adjacent workflows and provide replayable proof from the integrated revision | 25% |

Report `0.15 × M1 + 0.35 × M2 + 0.25 × M3 + 0.25 × M4` out of 100, without rounding up to pass. **Every milestone must reach 95, every required check must pass, and all approved feedback must be covered.** Never average across ideas to waive a miss. A failure in privacy, data integrity, authorization or the primary outcome always blocks acceptance. If the baseline disproves the premise, return the finding instead of building. If a live metric needs time, mark it pending and separate release readiness from realized benefit.

For UI tests, follow the host's light-mode and screenshot rules. Pair images with direct routes and interaction evidence. For nonvisual work, prefer test output, traces, diffs and verified readbacks. Attach evidence to individual checks, identifying the environment and revision. Report a blocker precisely if independent replay is unavailable.

### Portable handoff

Include this instruction with the filled card, replacing the bracketed facts. An unapproved card stays a proposal.

> Work only on [project, ID and revision] under [approval and limits]. Start at [source, revision and entry point]. Reproduce M1 before editing. Stop if the premise fails. Implement the agreed change and verify M2–M4. Return the diff, checks run, measured outcomes, proof per feedback ID, remaining risk and rollback instructions. Score each milestone from passed checks only. Missing or stale proof earns zero. Weight the four scores 15/35/25/25. Every milestone needs 95/100 and every required check must pass. Flag any blocked check for the lead to replay. Do not broaden scope or release without authorization.

## Calibration example with fictional evidence

Reject “repair the import retry button,” even if it costs operators an hour per week. Also reject “AI import assistant” when its only effect is to explain the same retry.

**Replace weekly branch consolidation · validate first · 90/100.** A controller currently collects exports, matches accounts, checks duplicates and creates a finance approval packet. Once branches connect approved sources, each week's packet assembles itself. Finance reviews only exceptions and signs off. The proposal replaces a complete process (40), repeats across branches (30), and combines existing connectors, matching rules and approval history (20).

F1 — Retire manual workbook assembly. F2 — Finance must authorize every posting. Test the idea with five synthetic weekly closes across ten branches. Measure the controller's full working time including corrections. Stop if existing automation already builds the same packet or matching requires a fresh manual mapping every week.

| Milestone | Checks and proof, all required |
| --- | --- |
| M1 | Time the five current closes including corrections, F1 (50). Verify recurring mappings against five known outputs and confirm the finance role, F2 (50). |
| M2 | Generate a complete balanced packet from ten branches, F1 (60). Reopen it with signed source lineage and a pending finance decision, F2 (40). |
| M3 | Replayed exports never duplicate amounts (40). Missing branches block posting (30). Unauthorized users cannot release a packet, F2 (30). |
| M4 | Across the five matched closes, median active time is at most one tenth of baseline with no manual workbook, F1 (60). All five totals match and every posting requires a finance decision, F2 (40). |

If duplicate prevention fails and everything else passes, the scores are 100, 100, 60 and 100. Total **90/100, blocked**. An accurate-looking preview cannot compensate for duplicate postings.
