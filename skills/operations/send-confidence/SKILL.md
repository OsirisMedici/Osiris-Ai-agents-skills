---
name: send-confidence
description: Score any client-facing or external deliverable (spreadsheet, report, doc, email, message, deck, or page) on a rigorous 0-100 send-readiness rubric before sending. Use whenever the user asks for a confidence score, confidence metric out of 100, "how confident are you to send this", "is this ready to send", or invokes send-confidence.
---

# Send Confidence Audit (0–100)

Evaluate whether a deliverable is genuinely ready to send to a client or external stakeholder, using **observed evidence from the final live output** — never memory, optimism, or rough estimates.

## Core Rules

1. **Verify the live final artifact first.** Before scoring, inspect the actual current state of the deliverable (e.g., fresh export/readback of the live sheet/doc, exact cell values/formulas, actual URLs, and a visual check of the rendered layout if visual).
2. **Never inflate scores.** Do not hand out 95–100/100 to sound reassuring. Award points strictly for verified evidence. Every unverified assumption, stale data cutoff, partial window, rounded metric, or visual defect **must** carry an explicit deduction.
3. **Separate blockers from caveats.** Every deduction must state `-N pts`, the concrete evidence, whether it is a **Blocker** or a **Non-blocker caveat**, and the fastest action to close it.
4. **Apply hard caps strictly.** High scores in other categories cannot mask a broken core requirement.

## 100-Point Scoring Rubric

| Dimension | Max | What earns full points |
|---|---:|---|
| **1. Requirement & Feedback Coverage** | 25 | Every explicit client/user ask, voice-note point, follow-up correction, and constraint is verified item-by-item in the live deliverable. Zero dropped items. |
| **2. Data Accuracy & Math Reconciliation** | 25 | Numbers reconcile to authoritative sources for the exact stated date window and timezone; zero formula errors (`#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`); totals, denominators, and units verified via fresh readback. |
| **3. Links, Access & Guardrail Integrity** | 15 | Every link resolves directly to the exact target (no broken, stale, or generic unfiltered links); sharing permissions and guardrails untouched; zero leaked internal drafts or credentials. |
| **4. Visual Craft & Format Fidelity** | 15 | Visually inspected in its final rendered form; matches the expected layout/template and reading flow; zero text clipping, broken wraps, clutter, or over-engineering. |
| **5. Freshness & Known-Gap Transparency** | 10 | Data cutoffs are current and explicitly dated; any partial periods, lagged CRM syncs, rounded platform figures, or unverified fields are clearly disclosed rather than hidden. |
| **6. Client Readiness & Actionability** | 10 | Recipient can scan the headline takeaway in <60 seconds; clear highlights and next steps; clean client-ready tone with no leftover draft tabs or internal bookkeeping noise. |

## Hard Caps (Non-Negotiable)

- **Cap at 69/100** if any of the following exist: a factual/math error, wrong date range, formula error, broken primary link, or violated guardrail/permission.
- **Cap at 74/100** if any explicit client feedback item is still missing or unaddressed.
- **Cap at 79/100** if the final live deliverable was not read back after the last edit.
- **Cap Visual Craft at 8/15** if a visual deliverable (sheet, deck, page, doc) was not visually inspected in its final rendered state.

## Decision Bands

- **95–100 — Send now:** Zero blockers, fresh reconciled sources, visually verified. Ready as-is.
- **85–94 — Ready to send (minor caveats noted):** All client asks, numbers, and layout are solid; only minor freshness or non-blocking caveats remain, and they are explicitly flagged for the sender.
- **70–84 — Fix before sending (unless urgent):** Meaningful data gap, stale source, or polish issue likely to trigger client follow-up questions.
- **0–69 — Do not send:** Active blocker(s) must be fixed first.

## Required Output Format

Keep the audit concise and decision-ready:

1. **Score & Verdict:** `XX / 100 — <Decision Band>` + one-sentence bottom line.
2. **Rubric Breakdown Table:** `Dimension | Score | Notes / Evidence` (6 rows + Total).
3. **Deductions & How to Reach 95+:** Bullet list of every deduction (`-N pts`, `Blocker` or `Non-blocker caveat`, exact reason, and the fastest fix if the user wants to close it).
4. **Recommendation:** Clear binary call — **Send now** (with optional disclosure line if relevant) or **Hold & fix X first**.
