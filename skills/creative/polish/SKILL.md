---
name: polish
description: End-to-end UI design, redesign, and visual polish workflow using taste anchors, 3-candidate arena exploration, Light-mode visual proof, and zero-slop verification. Use for polish, redesign, ui, ugly, make it look better, or visual upgrades.
---

# Polish

One workflow for UI design, redesigns, and visual polish. Never iterate 15 times on one weak draft. Anchor taste first, explore 3 real directions in parallel, strip visual slop, and prove the result in Light mode before asking for approval.

## 1. Reference and taste anchor

Before touching CSS or layout code, set the visual bar and constraints:

- Pull 1 to 3 concrete visual precedents that fit the screen: Linear (dense workflows, crisp type hierarchy), Notion (calm document chrome), Apple (spacing, restraint, legibility), Milanote (spatial boards), or the repo's existing Raven design system tokens and components.
- Inspect the live screen first and capture a Light-mode "before" screenshot so every change has a real baseline.
- Lock in three non-negotiables for the whole run:
  1. **Light mode first.** Design, verify, and screenshot in Light mode by default. Check dark mode only if the app supports it and Light mode is already clean.
  2. **Zero clutter and redundant chrome.** Cut duplicate titles, nested card-in-card wrappers, unnecessary sidebars, and decorative chrome. Every control earns its pixels.
  3. **Real data only.** Populate every view with realistic, domain-accurate data. Remove dummy text, placeholder counters, and sample clutter.
- For major redesigns or unclear navigation, run a quick `$grill-me` pass before building candidates.

## 2. Arena first (never polish one bad draft 15 times)

Do not lock into the first layout you think of. Run `$arena`-style parallel exploration:

- Build 3 meaningfully different candidate layouts or states in Ocean (`$boat-dev`), or in standalone HTML previews (`html_preview` and `html_render`) when fast layout approval helps before wiring app code.
- Make the 3 candidates genuinely distinct in hierarchy, density, or spatial layout, not minor color swaps.
- Grade all 3 against the taste anchor and the 3 non-negotiables.
- Pick the strongest structural base, then graft the sharpest details (spacing rhythm, control placement, typography, state styling) from the losing candidates into one coherent design.
- Drop the unused candidates cleanly so only the winning direction ships.

### Own-Files Contract (when using subagents)

- Give every subagent an explicit **owned-files list** (or an isolated worktree or arena folder) before it starts.
- A subagent MUST NOT edit any file outside its owned list; only the coordinator updates shared files (`package.json`, router, shared types, global styles) after subagents report back.
- Every subagent runs the relevant check on its slice before handing back.

## 3. Real visual proof (Light mode)

Verify the winning build visually in a real browser. Never rely on code inspection alone.

- Run browser checks autonomously in Light mode with the persistent `Default` profile (`open: false` in a background or off-screen tab, or headless Playwright). Switch to visible in-app Browser (`open: true`) only when Osiris explicitly invokes `$visible-test` or asks to watch. Never automate personal Chrome.
- Capture real Light-mode before and after screenshots across:
  - Desktop viewport (standard width, such as 1440px) and narrow viewport (tablet or mobile breakpoint).
  - Interactive and edge states: default, hover and focus, empty, loading, and error.
- Inspect every screenshot yourself. Fix alignment breaks, clipped text, weak contrast, dead whitespace, or broken overflow before moving on.

## 4. Zero-slop audit

Strip every visual and copy tell that makes a UI look generic or AI-generated:

- **Visual slop.** Remove generic gradients, heavy borders, thick drop shadows, rainbow status pills, oversized padding, duplicate page or card headers, and AI-looking card grids where a clean list or table belongs.
- **Copy slop.** Apply `$unslop` to all UI labels, headings, helper text, and empty states. Cut filler subtitles, marketing fluff, and redundant descriptions.
- **Deterministic verifier gate.** Run the repo's real verifier (`bun run verify`, typecheck, lint, and build) in Ocean and confirm exit `0`.
- **Runtime cleanliness.** Confirm zero browser console errors, zero uncaught page errors, and zero broken network assets on the rendered view.

## 5. Present clean side-by-side proof

Package the handoff so Osiris can approve in 10 seconds before any merge or deploy:

- Show real Light-mode before and after screenshots side by side (plus narrow and key state shots when relevant).
- Include the verified private Tailscale HTTPS preview link from Ocean (`$boat-dev`) so Osiris can click through live.
- Summarize in 3 to 5 short bullets: the taste anchor used, which arena direction won (and what was grafted), what slop was cut, and the verifier result.
- Wait for approval before merging or running `$ship-live`.
