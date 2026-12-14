---
name: visible-test
description: "Opt-in visible in-app Browser walkthrough (open: true, Default profile) of delivered changes so Osiris can watch. Use ONLY when Osiris explicitly invokes $visible-test or asks to watch."
---

# Visible app test

Let Osiris visually scan the latest delivered changes while the agent exercises them at the fastest reliable pace. The default is a quick walkthrough, with one meaningful normal path through every changed feature. The visible interaction is the main deliverable.

## Start the walkthrough promptly

- A bare `$visible-test` covers the latest completed delivery in this chat. A supplied URL chooses the target, not broader coverage. Whole-app testing requires an explicit request.
- Reuse the known preview URL, tab, build context, feature list and acceptance inventory from coding or the handoff. Keep a short checklist of changed features and their expected outcomes. Read only missing instructions or facts; use a targeted diff or source lookup to fill gaps. Avoid rebuilding an inventory that already exists.
- State the target and test-data boundary in one sentence, then begin visible interaction. Inventory formatting, extensive source review and report creation must not delay the first feature. Group features by shared entry point to reduce navigation.
- Confirm app identity and use available build evidence to connect the served app to the delivery. A URL query parameter alone does not prove the revision. Record uncertain build identity and qualify results; a missing or mismatched feature cannot pass for the intended build.
- If the target or change set is still missing after focused discovery, ask only for that missing context through the native question-input feature. Proceed with independently identifiable coverage while waiting.

## Browser execution (visible in-app Browser required)

Always run `$visible-test` live inside the session's **visible in-app Browser** (`preview_open` with `open: true` and persistent `Default` profile) so Osiris can watch every step in real time. Never pass `open: false`, never hide the run in a background/off-screen tab, and never substitute a headless browser (Playwright/Puppeteer) for `$visible-test` — watching the live walkthrough in the in-app Browser is the whole point of this skill.

Discover the in-app Browser's current API once per session and reuse it until the API or session changes. Follow applicable preview, host and browser-profile rules. Prefer real visible browser actions (`preview_act` click, hover, double-click, scroll, type, and `preview_open` with `open: true`) over invisible `preview_evaluate` clicks so Osiris can see the UI respond live.

One operator owns the tab. Continue in this chat unless the user explicitly requests another chat. If the in-app Browser tool itself is unavailable or fails to show the tab, report the exact limitation and retain the useful app tab for handoff. Never automate Osiris's personal Chrome browser. Source, HTTP and unit checks may support findings but cannot substitute for observed UI behavior.

## Exercise every changed feature

For each checklist item, enter through its visible UI, perform its primary action and observe the expected result before moving on. A successful click or an opened page alone does not establish that a feature works. For a visual-only change, inspect the affected appearance or layout in its intended state.

- Choose representative inputs that exercise the delivered behavior. Include a changed conditional branch or nearby regression when the implementation or a concrete risk makes it necessary. Use the current desktop viewport first and honor explicit device limits. Routine empty, invalid, permission, device and integration matrices belong to deeper acceptance.
- When saving or persistence is central, leave and reopen the view, or reload when needed, and verify the saved value. Verify relevant link destinations and record identity so stale state cannot masquerade as success.
- For event-driven features, use actual synthetic input with the required event, clock and identity prerequisites. Observe retained output, not just a scenario label or sample counter. Keep simulation evidence distinct from provider delivery and backend authorization.
- If a normal path fails, capture concise reproduction steps, expected versus observed behavior, affected identity and available proof. Mark dependent checks blocked and continue independent features. A walkthrough does not start an unrequested fix sprint or deployment.

Finish when every changed feature has an observed result or a specific unresolved status. Keep difficult or blocked features on the checklist.

## Move at the fastest reliable pace

- Reuse tab handles and precise known controls. Batch short deterministic sequences in one tool call when the supported API permits, such as filling known fields and submitting. Check the resulting state at meaningful boundaries. Observe asynchronous navigation or a new dialog before entering its controls.
- Use targeted visible text or DOM/AX state for outcome checks. Use screenshots for visual questions, meaningful feature-group milestones and failures. Reuse an observation that already proves the result; avoid duplicate full-page dumps or captures after each input.
- Stop a batch on an unexpected state, missing control or no-op. Inspect the affected area, retarget from fresh state, then resume. Use supported state-based waits when needed; avoid arbitrary sleeps and blind retries. Record repeated state loss as a possible bug.
- Capture concise screenshots at meaningful milestones so Osiris can review results afterward. Do not pause for approval between authorized routine steps, ask him to watch, or add artificial viewing delays.
- Narrate only the feature group, a material finding or a blocker. Keep sustained-work updates concise and at least once per minute. Do not narrate each click, display planning tables or promise an unmeasured speed multiplier.

## Preserve data and authorization

Use clearly named disposable QA copies in a verified isolated preview for mutations. Preserve original drafts, history and user data. A local-looking URL does not establish isolation from real records or providers.

Reuse existing authorization. If safe mutations are not established, continue read-only checks and ask only for missing consequential authorization. Invocation does not authorize live sends, purchases, charges, bookings, customer changes, enrollments, deployment or access expansion. Follow the tool's confirmation requirements.

Restore temporary settings, roles and access exceptions within the authorized test boundary. Leave useful QA evidence available and record remaining cleanup. Never reset all browser storage.

## Expand coverage only when warranted

For an explicit deep acceptance or full regression request, preserve the acceptance rubric and exercise its applicable variants, invalid/empty/unavailable states, permissions, recovery and supported layouts. Add targeted checks during a quick run when the actual change or observed failure warrants them, and state the reason briefly. A change to permissions, for example, needs the affected allowed and denied paths even in a quick walkthrough.

Deep acceptance stays within the requested components unless Osiris asks for the whole app. For a whole-app request, establish the finite inventory from current routes and implemented features, then track it to completion. Breadth and depth are separate choices; a quick whole-app walkthrough still exercises every inventoried feature's primary path. Retain existing acceptance criteria without claiming the quick run completed unexercised cases.

## Leave a compact, honest result

Update the existing project QA or handoff record as the run progresses or at closeout. Use a local task artifact if no project record exists. Keep the tested change set, URL, viewport, build evidence or uncertainty, data boundary and cleanup concise. Exclude credentials, session material and unrelated private data. Reuse evidence links rather than duplicating reports.

A short checklist with one line per feature is sufficient for a quick run. Include the action/input and observed outcome or blocker. Preserve these statuses:

- **Passed:** performed the relevant action and observed its expected outcome within the stated scope.
- **Failed:** observed a concrete mismatch with reproduction details and available proof.
- **Opened only:** saw the page or editor without exercising its behavior.
- **Blocked:** a named prerequisite or missing capability prevented the check.
- **Untested:** an in-scope feature or check has no evidence yet.

Keep unresolved checks visible in the existing rubric; name deferred variant groups briefly rather than building an exhaustive matrix for a quick run. A walkthrough pass is scoped to its exercised paths. Do not infer a whole-app pass, parity score or acceptance percentage from a smoke test, editor count or passing build.

Leave the useful app tab open through the supported handoff mechanism and follow the browser tool's marking and completion conventions. End with a short result, the most important bugs or limits, and the coverage-record link. Include available proof images only when they help explain the result; disclose unavailable capture instead of inventing paths.
