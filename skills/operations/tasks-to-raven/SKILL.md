---
name: tasks-to-raven
description: Extract every actionable task from the current chat, catch-up, call transcript, or review docs into a deduplicated P0/P1/P2 list for Raven Feedback — then wait for Osiris to pick which ones to add, update, mark Done, or launch. Use when Osiris wants to pull tasks from a chat/catch-up into Raven or Feedback.
---

# Extract Tasks to Raven (Pick & Approve)

Turn a noisy chat, WhatsApp catch-up, call recording, or meeting review into one clean, deduplicated task list for **Raven Feedback**, let Osiris choose which items make the cut, and only then execute.

## Hard Rules

1. **Never mutate before approval.** Do not create or edit any Raven Feedback card, Linear issue, ad budget, or client account until Osiris replies with the approved numbers.
2. **Respect the tracker boundary.** Client delivery, marketing, sales ops, and agency tasks go to the client's **Raven Feedback** board (resolve the board ID via ScaleHQ `registry/board-routing.json`). Software/product/dev builds go to **Linear** — flag any dev item clearly instead of silently dumping it into Feedback.
3. **Deduplicate against live cards first.** Read the target Raven board's open tasks before proposing anything so you never create duplicate cards.
4. **Keep it plain and fast to scan.** Write one crisp plain-English line per task so Osiris can approve in under 60 seconds.
5. **Every Raven task gets a smart due date (no undated cards).** Never create any task in Raven Feedback — in any sub-account — without a due date. Propose a smart, realistic due date on every item in the pick-list based on client commitments, urgency, and Osiris's execution speed (P0 = today, P1 = 1–3 days or stated deadline, P2 = 4–10 days), and always save the due date in Raven during execution.

## Step 1 — Sweep Every Source in Scope

Pull every concrete commitment, blocker, decision, follow-up, and request from:
- The current chat and any linked briefs, run sheets, or catch-up outputs.
- All relevant call transcripts/recordings or multi-meeting notes in scope (if there were multiple meetings, cross-check **all** of them so smaller items don't fall between meetings).

Skip vague ideas, already-settled items (unless they need to be logged as **Done**), and non-business chatter.

## Step 2 — Check Existing Raven Cards

Inspect open tasks on the target Raven Feedback board (via existing live read in context or a read-only check):
- If a task already has an open card, put it under **Existing Raven Cards to Update** (`U1`, `U2`, ...) with its direct clickable URL instead of proposing a duplicate.
- If a task was already finished today and should just be recorded, note `(already done — mark Done)`.

## Step 3 — Present the Clean Pick-List

**Formatting rule (CommonMark-safe):** Always use `###` headings followed by a blank line and `- **N.**` bullet items. Never start a bare ordered list (`5.`, `10.`) right after a bold line — CommonMark collapses it into a paragraph.

Use this exact structure:

```markdown
Confirmed — **nothing has been added or changed in Raven.**
Target board: [Board Name](https://raven.scaleadvertisement.com/...)

### P0 — Today (Urgent / Money / Security / Live Blockers)

- **1.** <Short imperative action> *(Due: <smart date>)* — <1-clause why/detail>
- **2.** ...

### P1 — This Week (Committed / High Leverage)

- **3.** ...

### P2 — Next 1–2 Weeks (Approved / Lower Urgency)

- **4.** ...

### Existing Raven Cards to Update (No New Card)

- **U1.** [CARD-ID](direct-url) (<Short name>) — <exact new info to append>

### Smaller / Extra Items Found (Optional)

- **E1.** <Minor commitment from recordings/catch-up that may be skipped>
```

Close with one line: *"Reply with the numbers to keep, cut, merge, reorder, mark Done, or launch in a new chat — I won't touch Raven until you approve."*

## Step 4 — Execute Only What Osiris Approves

Once Osiris replies with his picks:
1. **Skip everything not approved.** Never sneak in rejected or unmentioned numbers.
2. **Route browser work to Codex.** For Raven Feedback UI, Meta Ads, GHL, or Eden mutations, delegate to **Codex** (`delegate_task` in background, or `t3_thread_launch` when Osiris asks for a separate chat). Use the persistent `Default` T3 browser profile autonomously (`open: false`) in **Light mode**.
3. **Append-only on existing cards.** Never overwrite or delete prior text, links, or attachments when updating `U1/U2/...` cards — append a clearly dated update section.
4. **Mandatory smart due dates (no undated cards).** Always set a realistic due date on every Raven Feedback task you create — across every sub-account — and fill missing due dates on cards you update when appropriate. Never leave a newly created task under "No due date". Base dates on client deadlines, stated commitments (e.g. 24–48 hr promises), and Osiris's pace (P0 = today, P1 = 1–3 days, P2 = 4–10 days). Leave calendar time-blocking off unless Osiris asks.
5. **Verify before reporting done.** Reload and read back every created and updated card, confirm statuses (including any marked **Done**) and saved due dates (verify zero new cards remain under "No due date"), capture a **Light-mode proof screenshot** of the updated board, and return direct clickable URLs for every created/updated card plus the proof image.
