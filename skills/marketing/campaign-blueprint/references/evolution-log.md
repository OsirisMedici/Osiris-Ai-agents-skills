# Campaign Blueprint — Evolution Log

Record every structural improvement, editorial lesson, client constraint pattern, and browser-automation upgrade here so every future campaign starts at the latest bar.

## 2026-12-09 — Hospitality Architecture Campaign — Origin of the Blueprint
- Established the 7-arrow Freeform flow: `Market research → Writing queue → Ad ideas`, `Voice → Ad ideas`, `Examples → Ad ideas`, `Ad ideas + Working files + Creative inspiration → Creatives`.
- **Writing rule:** Rejected bullet-stack clever one-liners (`v2`); approved full plain sentences explaining one real problem, firm action, real proof, who it is for, and a specific CTA without naming an individual (`v3`).
- **Board hygiene:** Keep boards flat (one kind of thing per board); keep `Working files`, `Creative inspiration`, and `Creatives` strictly separate; group finished work in `Creatives / Dec-v1`, `Dec-v2`.
- **Creative rule:** Never invent big background words from the hook — use the real project/brand name that proves the work (unless the client forbids project names).

## 2026-12-10 — Engineering Consultancy Campaign
- Added optional 9th board (`Video scripts · <speakers> · <round>`) under `Ad ideas` feeding `Creatives` when running scripted founder Reels.
- **Client constraint rule:** When a client confirms project names cannot be used in ads, retain earlier versions as history and produce nameless revisions beside them (also check signage inside photos).
- **Two-voice separation:** Keep technical-authority and practical-intake founder voices distinct when a campaign features two speakers.

## 2026-12-10 — Residential Interiors Campaign
- **Upstream discipline lesson:** Always build every board (`Market research`, `Writing queue`, `Examples`, `Voice`) BEFORE writing ads or creating creatives. Missing evidence is a reason to research, never a reason to skip a board.
- Added Eden Reel `Fetch transcript` recipe and `timeoutMs: 60000` rule for long card typing.

## 2026-12-11 — Luxury Materials & Architecture Campaigns
- Crystallized the canonical 4×3 visual colour coding on the Freeform canvas: Purple (`Market research`), Green (`Writing queue`, `Voice`), Gold (`Examples`, `Ad ideas`, `Creative inspiration`), Coral (`Working files`, `Creatives`).
- Established dual-model copy colour coding (Orange + Blue, zero model names in card text) and aspirational, non-attacking enterprise tone.

## 2026-12-12 — Named `Campaign Blueprint` & Formalized Cross-Agent Skill
- Officially named the workflow **Campaign Blueprint** and formalized it as a cross-agent skill (`campaign-blueprint`, synced across Codex, Claude, and Antigravity/Gemini) with a 97/100 structural & depth rubric.
- **Eden automation upgrades verified:**
  - `inp.closest('form').requestSubmit()` submits `New board` modals reliably in React.
  - Exact Freeform board icon colour swatch titles mapped: `Acai` (Purple), `Eden` (Green), `Gooseberry` (Gold), `Cloudberry` (Coral).
  - Dispatching only `contextmenu` (without `pointerup`/`mouseup`) opens board colour menus without accidentally navigating into the board.
  - Verified `input[type=file][multiple]` accepts PDFs/images in batches (9–11 files) and rejects `.pptx` — extract `.pptx` slides to PNGs when preserving slide decks in `Working files`.
