---
name: t3-contribute
description: "Package any verified T3 Code finding, triage check, PR test, bug report, Ideas discussion, or bug-fix PR so it strictly follows pingdotgg/t3code's CONTRIBUTING.md and TRADEMARK.md before sharing. Use whenever Osiris wants to share or contribute anything to T3 Code."
---

# T3 Contribute

Turn finished T3 Code work, real daily-user bug finds, or open-PR tests into a compliant, maintainer-friendly contribution to `pingdotgg/t3code` without wasting tokens on rejected feature PRs or risking account bans.

## 1. Check live upstream policy first

Before routing or drafting, inspect the current `CONTRIBUTING.md` (in the active T3 checkout or `gh api repos/pingdotgg/t3code/contents/CONTRIBUTING.md`) so any newly updated rules (especially model eligibility, open PR limits, and `.github/VOUCHED.td`) are honored live.

## 2. Search before creating anything

Always search `pingdotgg/t3code` first across open issues, open PRs, recently merged PRs, and Ideas discussions:

- If an existing open PR already covers the bug or feature: **route to testing and commenting on that PR** ("a +1 + real test result beats another PR").
- If a recently merged PR already fixed an open issue: **route to a short confirmation comment** linking the merged PR and exact version tested.
- If an existing issue already describes the bug: **route to adding fresh repro evidence** (OS, arch, version, behavior) rather than opening a duplicate.

## 3. Pick the single compliant channel

Route every request to exactly one bucket and state why:

1. **Help close things (preferred, lowest-token, highest-value):**
   - Link a duplicate issue/PR to its original.
   - Confirm an open bug is fixed on the latest release (include exact version + OS).
   - Flag a dead/superseded PR with the link that replaced it.
   - Leave a verified real-world test comment on an open PR Osiris actually ran.
2. **Bug report → GitHub Issue** (`pingdotgg/t3code/issues`):
   - Real bug reproduced by Osiris on a recent release (exact version, OS/arch, crisp steps, expected vs actual, screenshot/video for UI).
3. **Feature or UX idea → Ideas Discussion** (`pingdotgg/t3code/discussions/categories/ideas`):
   - **Hard stop:** Never open an unsolicited feature PR on `pingdotgg/t3code` (they auto-close unless Osiris is in `.github/VOUCHED.td` or a maintainer explicitly asked for it). Even vouched contributors cannot submit UI overhauls, new providers, architecture/extension overhauls, new source control, auth methods, or new platforms.
   - Frame around the user problem + concrete daily-use evidence. Any link to `OsirisMedici/t3code` must clearly state it is an unofficial personal fork (`TRADEMARK.md`).
4. **Bug-fix PR → GitHub PR** (`pingdotgg/t3code/pulls`) — only when **all** gates pass:
   - Fixes a genuine bug (crash, regression, or measurable performance bug — not a behavior change disguised as a fix), OR links an explicit maintainer request / confirmed `.github/VOUCHED.td` membership.
   - **One problem per PR**, full surface coverage (contracts, server, clients, tests, docs), conventional commit title.
   - **Open PR limit:** Check Osiris's current open PR count on `pingdotgg/t3code` (`< 3` open PRs unless vouched).
   - **Model eligibility gate:** Check `CONTRIBUTING.md#models`. If the authoring model is excluded by upstream policy, stop and warn Osiris before filing.
   - **Real proof gate:** Show how the bug was found, how it was verified, and what was observed ("tests pass" alone is not proof). UI changes require before/after screenshots uploaded to GitHub (never committed); motion/timing requires a short video.
5. **Keep in personal fork only (`OsirisMedici/t3code`):**
   - For personal workflow features (like Skills Copilot or custom agency tweaks) that do not belong upstream; offer `/t3-build-in-public` if Osiris wants to share on X instead.

## 4. Non-negotiable safety & anti-ban gates

- **Never post automatically.** Always show the exact final draft and wait for Osiris's explicit "post it" before running any `gh issue create`, `gh pr create`, or `gh ... comment` command — or hand him copy-paste text to post himself.
- **Zero bot spam:** Never batch-comment or auto-triage issues Osiris did not actually verify. Never ping maintainers repeatedly, argue over a closure, or use alternate accounts.
- **Privacy & trademark scrub:** Remove secrets, API keys, local private paths, client names, and internal workspace details. Never imply unofficial fork builds are official T3 Code (`TRADEMARK.md`).
- **Voice & attribution:** Apply `unslop` — direct, concrete, 3–6 lines for comments, lead with the conclusion and facts. If Osiris explicitly asks an agent to post a GitHub comment on his behalf, follow `leaving-pr-comments` (`> [!NOTE]` attribution). If Osiris pastes it himself as his own verified comment, omit the agent callout.

## 5. Standard output

Every run returns four compact sections:
1. **Route verdict:** Chosen channel + exact `CONTRIBUTING.md` rule behind it.
2. **Upstream check:** Clickable links to any related issues, open PRs, or recently merged PRs.
3. **Compliance check:** Pass/fail on scope, duplicates, model rule, PR limit, proof requirements, and privacy/trademark scrub.
4. **Ready-to-share draft:** Final copy-paste text (plus proof checklist if screenshots/video are needed), holding all GitHub writes until Osiris explicitly approves.
