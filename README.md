# Osiris AI agent skills

Reusable skills for creative work, software development, marketing, operations and personal workflows. Each skill is a folder containing its instructions and any supporting resources.

[Team quick install](#team-quick-install) · [Browse all skills](#catalog) · [Install and use](#install-and-use) · [Download all skills](https://github.com/OsirisMedici/Osiris-Ai-agents-skills/archive/refs/heads/main.zip)

## Team quick install

To install the curated `team-best` pack across **Claude Code**, **Codex**, and **Cursor** in one step, paste this prompt into your AI agent:

```text
Install our team's AI skills from https://github.com/OsirisMedici/Osiris-Ai-agents-skills using the `team-best` pack. Run `curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash` (on Windows PowerShell, pipe `https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/skills/tools/osiris-skills-sync/scripts/sync.py` to `py -3 - --pack team-best --agents auto --apply`). Show me which tools and skills were installed, and remind me to reopen my session to load them.
```

Or run the one-line installer directly in your terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash
```

What this does:
- Auto-detects Claude Code (`~/.claude/skills`), Codex (`~/.codex/skills`), and Cursor (`~/.cursor/skills`), or targets all three if none exist yet. Pass `--agents all` or `--agents claude,cursor` to choose explicitly.
- Installs only the curated `team-best` pack (leaving personal workflows out) and pins `team-best` for future updates.
- Preserves any local custom edits as untouched variants and backs up tracked skills before upgrading them.

<!-- team-pack:begin -->
`team-best` includes 24 curated skills from [packs/team-best.json](packs/team-best.json).

| Skill | Category | What it does | |
| --- | --- | --- | --- |
| `80-20-next` | Tools and chat workflows | Turn a chat's latest results into three ranked next steps with prompts ready to paste. | [Open skill](skills/tools/80-20-next/SKILL.md) |
| `babysit-pr` | Engineering | Monitor a pull request, resolve review findings and follow its required checks. | [Open skill](skills/engineering/babysit-pr/SKILL.md) |
| `chat-rescue` | Operations and planning | Read a stuck chat and explain the decision needed to move it forward. | [Open skill](skills/operations/chat-rescue/SKILL.md) |
| `client-research` | Marketing and sales planning | Build a sourced client research folder covering the company, market, audience and marketing gaps. | [Open skill](skills/marketing/client-research/SKILL.md) |
| `council` | Engineering | Collect independent reviews from three model providers and reconcile their findings. | [Open skill](skills/engineering/council/SKILL.md) |
| `excalidraw-diagram` | Creative and product design | Create an editable Excalidraw diagram with planned layout, readable labels and meaningful colors. | [Open skill](skills/creative/excalidraw-diagram/SKILL.md) |
| `file-pr` | Engineering | Open a concise pull request describing the problem, change and verification. | [Open skill](skills/engineering/file-pr/SKILL.md) |
| `full-flow` | Engineering | Carry a software outcome through clarification, specification, implementation, review and delivery. | [Open skill](skills/engineering/full-flow/SKILL.md) |
| `gap-check` | Tools and chat workflows | Score delivered work against its original plan or inspiration and explain the gaps, causes and fixes. | [Open skill](skills/tools/gap-check/SKILL.md) |
| `hallmark` | Creative and product design | Design or audit a website with a deliberate visual direction and browser review. | [Open skill](skills/creative/hallmark/SKILL.md) |
| `hooks` | Writing | Write distinct editorial ad hooks from an article's evidence, audience and central tension. | [Open skill](skills/writing/hooks/SKILL.md) |
| `leaving-pr-comments` | Engineering | Write actionable GitHub review comments with the context needed to assess each finding. | [Open skill](skills/engineering/leaving-pr-comments/SKILL.md) |
| `meta-ads-insights` | Meta advertising | Audit a selected Meta ad account and prepare a campaign plan using official Ads tools. | [Open skill](skills/meta/meta-ads-insights/SKILL.md) |
| `modernize` | Engineering | Update an older pull request against its current base and resolve resulting conflicts. | [Open skill](skills/engineering/modernize/SKILL.md) |
| `osiris-skills-sync` | Tools and chat workflows | Install and update this library or curated packs across Claude Code, Codex and Cursor, or publish reviewed additions. | [Open skill](skills/tools/osiris-skills-sync/SKILL.md) |
| `pick-ui-library` | Engineering | Choose a UI library after checking the project's existing dependencies and interaction needs. | [Open skill](skills/engineering/pick-ui-library/SKILL.md) |
| `product-motion` | Creative and product design | Design and implement UI animation that explains state changes and supports the user's task. | [Open skill](skills/creative/product-motion/SKILL.md) |
| `scale-design-toolkit` | Creative and product design | Apply shared design references, briefs and review guidance to the current project's scope. | [Open skill](skills/creative/scale-design-toolkit/SKILL.md) |
| `send-confidence` | Operations and planning | Score any client-facing or external deliverable from 0 to 100 with hard caps before sending. | [Open skill](skills/operations/send-confidence/SKILL.md) |
| `ship-to-95` | Engineering | Benchmark delivered work against top reference apps and iterate until every dimension reaches at least 95 out of 100. | [Open skill](skills/engineering/ship-to-95/SKILL.md) |
| `takeover` | Engineering | Inspect and continue existing work on a pull request, branch or agent handoff. | [Open skill](skills/engineering/takeover/SKILL.md) |
| `unslop` | Writing | Edit writing to remove filler, formulaic phrasing and common AI writing patterns. | [Open skill](skills/writing/unslop/SKILL.md) |
| `verify` | Tools and chat workflows | Check a completed artifact against its intended result and report observed gaps. | [Open skill](skills/tools/verify/SKILL.md) |
| `visible-test` | Engineering | Run a fast visible browser walkthrough of every changed feature and report verified pass or fail results. | [Open skill](skills/engineering/visible-test/SKILL.md) |
<!-- team-pack:end -->

## Catalog

<!-- skill-catalog:begin -->
135 skills across 10 categories. Click **Open skill** to read its instructions and requirements.

### Creative and product design

| Skill | What it does | |
| --- | --- | --- |
| `canvas-visualize` | Create and revise editable diagrams on Canvas Whiteboard using native Excalidraw objects. | [Open skill](skills/creative/canvas-visualize/SKILL.md) |
| `content-engine-osiris` | Operate a local caption-first content engine for Instagram carousels and static posts. | [Open skill](skills/creative/content-engine-osiris/SKILL.md) |
| `crayon-scale` | Turn a product discussion into editable Crayon UI designs and an implementation handoff. | [Open skill](skills/creative/crayon-scale/SKILL.md) |
| `creative` | Generate branded HTML static posts and carousels from a reusable client style blueprint. | [Open skill](skills/creative/creative/SKILL.md) |
| `eden-ingestion-pattern` | Design a content vault with low-cost URL ingestion and explicit processing states. | [Open skill](skills/creative/eden-ingestion-pattern/SKILL.md) |
| `eden-workspace-feel` | Apply Eden-inspired workspace interactions to a creative product using supplied references. | [Open skill](skills/creative/eden-workspace-feel/SKILL.md) |
| `edits-video-workflow` | Edit short videos in Instagram Edits with cuts, captions, overlays and continuity checks. | [Open skill](skills/creative/edits-video-workflow/SKILL.md) |
| `excalidraw-diagram` | Create an editable Excalidraw diagram with planned layout, readable labels and meaningful colors. | [Open skill](skills/creative/excalidraw-diagram/SKILL.md) |
| `hallmark` | Design or audit a website with a deliberate visual direction and browser review. | [Open skill](skills/creative/hallmark/SKILL.md) |
| `hatch-pet` | Create, validate and package an animated agent pet from artwork or a character reference. | [Open skill](skills/creative/hatch-pet/SKILL.md) |
| `image-prompt-builder` | Create three image prompt variations from reference and subject photos, plus a reusable style blueprint. | [Open skill](skills/creative/image-prompt-builder/SKILL.md) |
| `json-prompt-generator` | Translate an image reference into a structured JSON prompt with composition, lighting and materials. | [Open skill](skills/creative/json-prompt-generator/SKILL.md) |
| `osiris-brand` | Develop personal posts and threads using the author's supplied voice, context and feedback. | [Open skill](skills/creative/osiris-brand/SKILL.md) |
| `osiris-tweets` | Draft personal tweets from real observations and refine them using the author's feedback. | [Open skill](skills/creative/osiris-tweets/SKILL.md) |
| `pitch-deck-pdf` | Create an editable marketing pitch deck and visually verified PDF from a supplied brief. | [Open skill](skills/creative/pitch-deck-pdf/SKILL.md) |
| `polish` | Run an end-to-end UI design and visual polish workflow using taste anchors, 3-candidate arena exploration, Light-mode proof, and zero-slop verification. | [Open skill](skills/creative/polish/SKILL.md) |
| `product-motion` | Design and implement UI animation that explains state changes and supports the user's task. | [Open skill](skills/creative/product-motion/SKILL.md) |
| `reference` | Decode a visual reference into a reusable blueprint and a prompt with chosen content substitutions. | [Open skill](skills/creative/reference/SKILL.md) |
| `scale-cinematic-web` | Design a cinematic marketing hero or landing-page section that fits the project's brand. | [Open skill](skills/creative/scale-cinematic-web/SKILL.md) |
| `scale-design-toolkit` | Apply shared design references, briefs and review guidance to the current project's scope. | [Open skill](skills/creative/scale-design-toolkit/SKILL.md) |
| `stageshow` | Create still product illustrations and short animated UI demos around a focused story. | [Open skill](skills/creative/stageshow/SKILL.md) |
| `stich` | Edit a video timeline, captions and exports through the Stich editor's tools. | [Open skill](skills/creative/stich/SKILL.md) |
| `tesseract-design` | Create editable static Tesseract compositions and rendered images for graphics or UI concepts. | [Open skill](skills/creative/tesseract-design/SKILL.md) |
| `tesseract-editor` | Build or modify browser controls for editing and saving Tesseract projects. | [Open skill](skills/creative/tesseract-editor/SKILL.md) |
| `tesseract-motion` | Create editable Tesseract motion graphics and overlays for a focused visual beat. | [Open skill](skills/creative/tesseract-motion/SKILL.md) |
| `tesseract-video` | Edit footage in Tesseract with dialogue-aware cuts, sound design, mixing and graphics. | [Open skill](skills/creative/tesseract-video/SKILL.md) |
| `tl` | Build a visual-first startup launch page: study live reference sites, approve 1:1 mock-ups, then ship a verified private preview. | [Open skill](skills/creative/tl/SKILL.md) |
| `visual` | Decode an image reference and filled intake into text and JSON image prompts in one saved session. | [Open skill](skills/creative/visual/SKILL.md) |
| `weftcut` | Edit a video timeline, captions and exports through the WeftCut editor's tools. | [Open skill](skills/creative/weftcut/SKILL.md) |
| `working-todo-builder` | Build a portable project planning page with editable tasks, decisions and progress. | [Open skill](skills/creative/working-todo-builder/SKILL.md) |

### Engineering

| Skill | What it does | |
| --- | --- | --- |
| `arena` | Spawn parallel candidates on the same task, pick the strongest base, and graft the best parts of the losers into it. | [Open skill](skills/engineering/arena/SKILL.md) |
| `babysit-pr` | Monitor a pull request, resolve review findings and follow its required checks. | [Open skill](skills/engineering/babysit-pr/SKILL.md) |
| `blast-radius` | Trace what a change could break beyond the diff and prove safety by running real code. | [Open skill](skills/engineering/blast-radius/SKILL.md) |
| `boat-dev` | Develop, build, test, and preview a project inside an isolated Boat.dev sandbox with GitHub handoff. | [Open skill](skills/engineering/boat-dev/SKILL.md) |
| `build` | Run an end-to-end feature workflow from scope check through Ocean build, deterministic verification, adversarial review, PR, and cleanup. | [Open skill](skills/engineering/build/SKILL.md) |
| `catch-up` | Bring an old thread back into flow with a short status, or close out its work when it is no longer needed. | [Open skill](skills/engineering/catch-up/SKILL.md) |
| `council` | Collect independent reviews from three model providers and reconcile their findings. | [Open skill](skills/engineering/council/SKILL.md) |
| `file-pr` | Open a concise pull request describing the problem, change and verification. | [Open skill](skills/engineering/file-pr/SKILL.md) |
| `fix-bug` | Run an end-to-end bugfix workflow from minimal reproduction and root-cause diagnosis through a permanent regression guardrail and PR. | [Open skill](skills/engineering/fix-bug/SKILL.md) |
| `full-flow` | Carry a software outcome through clarification, specification, implementation, review and delivery. | [Open skill](skills/engineering/full-flow/SKILL.md) |
| `full-send` | Complete authorized development through testing, review and a merged pull request. | [Open skill](skills/engineering/full-send/SKILL.md) |
| `full-stop` | Complete development and review, then leave the pull request ready for the user to merge. | [Open skill](skills/engineering/full-stop/SKILL.md) |
| `grill-me` | Run a relentless spec interview to sharpen a plan, architecture, or migration before coding. | [Open skill](skills/engineering/grill-me/SKILL.md) |
| `interrogate` | Challenge changes from independent review angles to surface blind spots, edge cases, and regressions before shipping. | [Open skill](skills/engineering/interrogate/SKILL.md) |
| `leaving-pr-comments` | Write actionable GitHub review comments with the context needed to assess each finding. | [Open skill](skills/engineering/leaving-pr-comments/SKILL.md) |
| `modernize` | Update an older pull request against its current base and resolve resulting conflicts. | [Open skill](skills/engineering/modernize/SKILL.md) |
| `nightly-ten` | Propose ten high-leverage product or workflow leaps from the current repo and chat, then build and verify approved ideas. | [Open skill](skills/engineering/nightly-ten/SKILL.md) |
| `parallel-10` | Coordinate ten focused subagents in waves on one Ocean machine after a verified spec, verifier, and file-ownership map exist. | [Open skill](skills/engineering/parallel-10/SKILL.md) |
| `pick-ui-library` | Choose a UI library after checking the project's existing dependencies and interaction needs. | [Open skill](skills/engineering/pick-ui-library/SKILL.md) |
| `pr-sweep` | Rank a set of PRs by win and shipping risk with a three-model review panel and merge only the unanimous low-risk ones. | [Open skill](skills/engineering/pr-sweep/SKILL.md) |
| `ship-live` | Deploy the intended release to its official app and verify the changed live workflow. | [Open skill](skills/engineering/ship-live/SKILL.md) |
| `ship-to-95` | Benchmark delivered work against top reference apps and iterate until every dimension reaches at least 95 out of 100. | [Open skill](skills/engineering/ship-to-95/SKILL.md) |
| `sol-loop` | Review code with a Sol reviewer, resolve substantive findings and recheck affected changes. | [Open skill](skills/engineering/sol-loop/SKILL.md) |
| `spec` | Turn a rough idea or voice note into a sharp 4-Line Kickoff Card before editing code. | [Open skill](skills/engineering/spec/SKILL.md) |
| `t3-contribute` | Package a verified T3 Code finding, bug report or fix so it follows the upstream contribution rules. | [Open skill](skills/engineering/t3-contribute/SKILL.md) |
| `takeover` | Inspect and continue existing work on a pull request, branch or agent handoff. | [Open skill](skills/engineering/takeover/SKILL.md) |
| `vet-pr` | Run a fast cross-model check on one PR with three blunt questions and return Merge, Simplify or Drop. | [Open skill](skills/engineering/vet-pr/SKILL.md) |
| `visible-test` | Run a fast visible browser walkthrough of every changed feature and report verified pass or fail results. | [Open skill](skills/engineering/visible-test/SKILL.md) |

### Knowledge and research

| Skill | What it does | |
| --- | --- | --- |
| `capture` | Save the user's own insights and frameworks in their words, organized by topic. | [Open skill](skills/knowledge/capture/SKILL.md) |
| `future-project` | Extract a build idea from supplied content and save its mechanism, relevance and smallest version. | [Open skill](skills/knowledge/future-project/SKILL.md) |
| `idea` | Capture a raw content idea quickly while preserving the user's original words. | [Open skill](skills/knowledge/idea/SKILL.md) |
| `ingest` | Organize raw content into linked wiki pages and archive processed source files. | [Open skill](skills/knowledge/ingest/SKILL.md) |
| `knowledge-capture` | Save structured notes and a linked wiki summary from a supplied article, video or other source. | [Open skill](skills/knowledge/knowledge-capture/SKILL.md) |
| `lint` | Audit a knowledge wiki for stale records, orphaned pages, missing links and unprocessed sources. | [Open skill](skills/knowledge/lint/SKILL.md) |
| `obsidian-mind` | Add Obsidian structure, concept notes and navigation while preserving existing note content. | [Open skill](skills/knowledge/obsidian-mind/SKILL.md) |
| `vault-research` | Research a topic across selected sources and save a cited reference document in a knowledge vault. | [Open skill](skills/knowledge/vault-research/SKILL.md) |

### Legacy creative workflows

These three older workflows are retained for reference. Use [creative](skills/creative/creative/SKILL.md) for the current HTML creative workflow.

| Skill | What it does | |
| --- | --- | --- |
| `blueprint-index` | Index reference images into style blueprints for the legacy Scene Engine workflow. | [Open skill](skills/legacy/blueprint-index/SKILL.md) |
| `carousel` | Build a six-slide HTML carousel using the legacy Scale brand workflow. | [Open skill](skills/legacy/carousel/SKILL.md) |
| `scene-engine` | Generate image prompts from a selected style blueprint using the legacy Scene Engine workflow. | [Open skill](skills/legacy/scene-engine/SKILL.md) |

### Marketing and sales planning

| Skill | What it does | |
| --- | --- | --- |
| `ads-to-calls` | Map ad campaigns to lead callers, calling hours, scripts and sales feedback. | [Open skill](skills/marketing/ads-to-calls/SKILL.md) |
| `campaign-blueprint` | Build, audit, or upgrade a client ad campaign in Eden using the 8-board Freeform Campaign Blueprint workflow. | [Open skill](skills/marketing/campaign-blueprint/SKILL.md) |
| `client-research` | Build a sourced client research folder covering the company, market, audience and marketing gaps. | [Open skill](skills/marketing/client-research/SKILL.md) |

### Meta advertising

| Skill | What it does | |
| --- | --- | --- |
| `meta-ads-insights` | Audit a selected Meta ad account and prepare a campaign plan using official Ads tools. | [Open skill](skills/meta/meta-ads-insights/SKILL.md) |
| `meta-ads-manager` | Inspect Meta campaigns and apply specifically approved entity renames with saved-state verification. | [Open skill](skills/meta/meta-ads-manager/SKILL.md) |

### Operations and planning

| Skill | What it does | |
| --- | --- | --- |
| `artifact-template-marketing-review` | Create a source-backed client marketing review in the approved spreadsheet format. | [Open skill](skills/operations/artifact-template-marketing-review/SKILL.md) |
| `browser-fastpath` | Save a verified browser workflow so an agent can repeat it with fewer steps. | [Open skill](skills/operations/browser-fastpath/SKILL.md) |
| `chat-rescue` | Read a stuck chat and explain the decision needed to move it forward. | [Open skill](skills/operations/chat-rescue/SKILL.md) |
| `chief` | Run a pinned, talk-only T3 Code command hub that checks every open chat and routes work to the chats that already own it. | [Open skill](skills/operations/chief/SKILL.md) |
| `clean-pinned-tasks` | Review pinned Codex chats and unpin inactive items while preserving protected work. | [Open skill](skills/operations/clean-pinned-tasks/SKILL.md) |
| `client-ops` | Pull live WhatsApp, Raven CRM, and Feedback context into a 30-second brief and draft a copy-paste reply without sending. | [Open skill](skills/operations/client-ops/SKILL.md) |
| `client-update` | Record a client interaction across its existing wiki, working memory and active notes. | [Open skill](skills/operations/client-update/SKILL.md) |
| `cockpit` | Combine current tasks, calendars and workspace notes into one daily operations page. | [Open skill](skills/operations/cockpit/SKILL.md) |
| `end-of-day` | Review completed commitments and prepare tomorrow's ranked priorities in the existing workspace. | [Open skill](skills/operations/end-of-day/SKILL.md) |
| `feedback-to-issue` | Route a request between Feedback and GitHub while reusing the record that owns the work. | [Open skill](skills/operations/feedback-to-issue/SKILL.md) |
| `feedback-to-issue-cleanup` | Clean up a GitHub issue while preserving useful information and distinct proof images. | [Open skill](skills/operations/feedback-to-issue-cleanup/SKILL.md) |
| `focused-task-chats` | Keep delegated execution focused on one outcome with a self-contained handoff. | [Open skill](skills/operations/focused-task-chats/SKILL.md) |
| `fti-feedback-task-intake` | Capture spoken or written work requests as structured tasks in Feedback. | [Open skill](skills/operations/fti-feedback-task-intake/SKILL.md) |
| `ghl-visual-newsletter-by-scale` | Create reusable native GoHighLevel newsletters and verify their saved previews. | [Open skill](skills/operations/ghl-visual-newsletter-by-scale/SKILL.md) |
| `github-issue-report` | Turn a GitHub issue into a client progress report PDF with outcomes and proof images. | [Open skill](skills/operations/github-issue-report/SKILL.md) |
| `github-issue-to-pdf` | Export a GitHub issue as a continuous light-mode PDF preserving its text and useful proof. | [Open skill](skills/operations/github-issue-to-pdf/SKILL.md) |
| `go-highlevel-operator` | Inspect and operate authorized GoHighLevel workflows, contacts and integrations. | [Open skill](skills/operations/go-highlevel-operator/SKILL.md) |
| `good-morning` | Read current work records and present today's priorities, blockers and starting action. | [Open skill](skills/operations/good-morning/SKILL.md) |
| `issue-work-log` | Update an existing GitHub issue with client-shareable progress and actual proof files. | [Open skill](skills/operations/issue-work-log/SKILL.md) |
| `keystone` | Process project calls into transcripts, decisions, owned tasks and the next meeting brief. | [Open skill](skills/operations/keystone/SKILL.md) |
| `life-compass` | Plan future priorities and time blocks in the user's configured planning calendar. | [Open skill](skills/operations/life-compass/SKILL.md) |
| `life-log` | Build a historical calendar record from computer activity and the user's recollections. | [Open skill](skills/operations/life-log/SKILL.md) |
| `mac-rescue` | Diagnose Mac memory and disk pressure and carry out the user's approved cleanup plan. | [Open skill](skills/operations/mac-rescue/SKILL.md) |
| `night-chief` | Give quiet, phone-friendly T3 Code approval cards at night, reusing Chief's checks and existing worker chats. | [Open skill](skills/operations/night-chief/SKILL.md) |
| `osiris-t3` | Guide work across a configured T3 setup, its machines, connections and fork maintenance. | [Open skill](skills/operations/osiris-t3/SKILL.md) |
| `power-list` | Build a focused work session from real solo tasks, ordered by momentum and estimated effort. | [Open skill](skills/operations/power-list/SKILL.md) |
| `proof-of-work-log` | Write a structured proof log describing the work, outcome and supporting screenshots. | [Open skill](skills/operations/proof-of-work-log/SKILL.md) |
| `refresh` | Move unfinished tasks above completed ones within each existing priority-list section. | [Open skill](skills/operations/refresh/SKILL.md) |
| `resume-chats` | Find T3 Code chats stopped by a network drop, sleep or provider error and resume only the safe ones. | [Open skill](skills/operations/resume-chats/SKILL.md) |
| `right-now` | Use the current time, planning calendar and live tasks to suggest useful next actions. | [Open skill](skills/operations/right-now/SKILL.md) |
| `scalehq` | Audit and repair links between GitHub issues and the correct Feedback boards and tasks. | [Open skill](skills/operations/scalehq/SKILL.md) |
| `send-confidence` | Score any client-facing or external deliverable from 0 to 100 with hard caps before sending. | [Open skill](skills/operations/send-confidence/SKILL.md) |
| `sweep` | Run an end-of-day cleanup across MacBook RAM and storage, external archive drive, VPS, Ocean, GitHub, Linear, and Feedback with Before/After verification. | [Open skill](skills/operations/sweep/SKILL.md) |
| `tasks-to-raven` | Turn a chat, catch-up or call into a deduplicated P0/P1/P2 task list for Raven Feedback and act only on the numbers approved. | [Open skill](skills/operations/tasks-to-raven/SKILL.md) |
| `team-ea` | Run an internal team WhatsApp EA workflow via wacli to scan chats and voice notes, report open items, and execute authorized follow-ups. | [Open skill](skills/operations/team-ea/SKILL.md) |
| `team-standup` | Read a selected Slack standup channel and summarize each person's latest update. | [Open skill](skills/operations/team-standup/SKILL.md) |
| `therapy` | Offer a slower reflective conversation when the user explicitly wants emotional support. | [Open skill](skills/operations/therapy/SKILL.md) |
| `training` | Record a training partner, the SOP being developed and concrete learning outcomes. | [Open skill](skills/operations/training/SKILL.md) |
| `triage` | Process task choices and move selected work between active, delegated and deferred lists. | [Open skill](skills/operations/triage/SKILL.md) |
| `update-osiris-t3` | Update a configured T3 fork to an upstream release while preserving adopted local fixes. | [Open skill](skills/operations/update-osiris-t3/SKILL.md) |
| `veronica` | Keep a voice conversation here while routing authorized execution to a focused chat. | [Open skill](skills/operations/veronica/SKILL.md) |
| `watchlist` | Maintain configured movie and series lists or find and verify requested playback. | [Open skill](skills/operations/watchlist/SKILL.md) |
| `whatsapp-catchup` | Review WhatsApp history from a chosen checkpoint and organize sourced tasks and decisions. | [Open skill](skills/operations/whatsapp-catchup/SKILL.md) |
| `yt-pick` | Help choose videos from a playlist, find material on a topic or investigate a video's project. | [Open skill](skills/operations/yt-pick/SKILL.md) |
| `yumsss` | Log reported food, drinks and weigh-ins in a configured diary with labeled nutrition estimates. | [Open skill](skills/operations/yumsss/SKILL.md) |

### Tools and chat workflows

| Skill | What it does | |
| --- | --- | --- |
| `80-20-next` | Turn a chat's latest results into three ranked next steps with prompts ready to paste. | [Open skill](skills/tools/80-20-next/SKILL.md) |
| `cli-hub-meta-skill` | Find agent-friendly command line tools for a requested professional workflow. | [Open skill](skills/tools/cli-hub-meta-skill/SKILL.md) |
| `gap-check` | Score delivered work against its original plan or inspiration and explain the gaps, causes and fixes. | [Open skill](skills/tools/gap-check/SKILL.md) |
| `handoff` | Compact a long or noisy thread into a 1-page brief and launch a fresh T3 Code chat without settling the old thread. | [Open skill](skills/tools/handoff/SKILL.md) |
| `new-chat` | Launch one independent chat with a focused handoff and leave its follow-up there. | [Open skill](skills/tools/new-chat/SKILL.md) |
| `osiris-skills-sync` | Install and update this library or curated packs across Claude Code, Codex and Cursor, or publish reviewed additions. | [Open skill](skills/tools/osiris-skills-sync/SKILL.md) |
| `usage` | Read Claude usage limits and reset times through the user's authorized signed-in account. | [Open skill](skills/tools/usage/SKILL.md) |
| `verify` | Check a completed artifact against its intended result and report observed gaps. | [Open skill](skills/tools/verify/SKILL.md) |

### Writing

| Skill | What it does | |
| --- | --- | --- |
| `hooks` | Write distinct editorial ad hooks from an article's evidence, audience and central tension. | [Open skill](skills/writing/hooks/SKILL.md) |
| `t3-build-in-public` | Draft build-in-public X posts for OsirisMedici/t3code fork work with trademark safety, primary proof, and build-log tracking. | [Open skill](skills/writing/t3-build-in-public/SKILL.md) |
| `title` | Write five article title and dek options, check their clarity and recommend the strongest. | [Open skill](skills/writing/title/SKILL.md) |
| `tweet` | Draft high-signal personal-brand X posts and threads directly in x.com/compose/post via T3 Browser without auto-posting. | [Open skill](skills/writing/tweet/SKILL.md) |
| `unslop` | Edit writing to remove filler, formulaic phrasing and common AI writing patterns. | [Open skill](skills/writing/unslop/SKILL.md) |

### YouTube

| Skill | What it does | |
| --- | --- | --- |
| `recordly-to-youtube` | Turn a Recordly recording into a YouTube upload with a transcript-based title and thumbnail. | [Open skill](skills/youtube/recordly-to-youtube/SKILL.md) |
| `youtube-cleaner` | Organize Watch Later videos into selected playlists while preserving the chosen keep set. | [Open skill](skills/youtube/youtube-cleaner/SKILL.md) |
| `youtube-watch-later` | Add requested YouTube videos to the user's Watch Later playlist and verify each save. | [Open skill](skills/youtube/youtube-watch-later/SKILL.md) |

<!-- skill-catalog:end -->

## Install and use

You need Git and Python 3.9 or later for the installer and sync helper.

For the curated team pack across Claude Code, Codex, and Cursor:

```sh
curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash
```

To target all three tools explicitly or preview before installing:

```sh
curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash -s -- --agents all
curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash -s -- --dry-run
```

On Windows PowerShell (without bash), pipe `sync.py` directly into Python:

```powershell
Invoke-RestMethod https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/skills/tools/osiris-skills-sync/scripts/sync.py | py -3 - --pack team-best --agents auto --apply
```

To install the entire library into Codex (`~/.codex/skills`, or `$CODEX_HOME/skills` when configured):

```sh
git clone https://github.com/OsirisMedici/Osiris-Ai-agents-skills.git
cd Osiris-Ai-agents-skills
python3 skills/tools/osiris-skills-sync/scripts/sync.py --apply
```

Use `--skills-dir /path/to/skills` for a single custom directory, or `--agents claude,codex,cursor` for specific tools. Reopen your agent session after installation.

To install one skill, click its **Open skill** link above, inspect the instructions and requirements, then copy its entire folder into your agent's skill directory. Keep its supporting files together. Review an existing same-name installation before replacing it. The **Download all skills** link provides the repository ZIP without requiring Git.

Invoke a skill by its frontmatter name, for example:

```text
$full-flow Build the feature described in this issue.
$crayon-scale Design the product flow we discussed.
$title /path/to/article.md
```

Claude Code users can use the corresponding slash command, such as `/title`, after installing the folder in their supported skills directory.

For later updates, run the sync helper again or invoke [`$osiris-skills-sync`](skills/tools/osiris-skills-sync/SKILL.md). Run the helper without `--apply` to preview changes. It backs up tracked packages before updating them and preserves differing local copies for review. Pulling requires no GitHub account.

## Requirements and private configuration

Some skills need a particular application, operating system, connected service or tool. Read the skill before installing its dependencies. An editor skill needs its editor; a calendar, task or advertising skill needs an authorized connection to that service.

Workspace paths in the public packages describe layouts to resolve in your own setup. Private client files, account mappings, calendar IDs, personal profiles, browser sessions and credentials are not included. Installing a skill does not execute it or grant permission to contact people, publish content or change an external service.

The custom vault research workflow is published as `vault-research` so it can coexist with a separate engineering skill named `research`. The legacy index workflow uses its original frontmatter command, `blueprint-index`.

## Publication records

The [gap-check publication record](docs/gap-check-publication-2026-11-24.json) records its source, file hashes and validation.

The [24 November 2026 publication record](docs/skill-sync-2026-11-24.md) covers the latest additions, public-copy transformations, exclusions and checks. The [source inventory](docs/skill-sync-2026-11-24.json) records hashes and provenance. The [sync inventory](docs/skill-sync-inventory.json) lists every published package and file hash.

Earlier records remain available in [collection notes](docs/collection-notes.md), [VPS collection notes](docs/vps-collection-notes.md), [31 October sync](docs/skill-sync-2026-10-31.md), [6 November sync](docs/skill-sync-2026-11-06.md), [17 November publication](docs/skill-sync-2026-11-17.md) and [19 November new-chat publication](docs/new-chat-publication-2026-11-19.json). Their package counts and exclusions describe those earlier collections.

## Maintenance

Follow [AGENTS.md](AGENTS.md). Keep each package in `skills/<category>/<skill-name>/`, preserve attribution and existing licenses, and leave system/plugin/vendor collections outside this custom library. No new license is implied by public visibility.

When adding a skill, add a one-sentence description to [the catalog source](docs/skill-catalog.json), then run:

```sh
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
```

The catalog check rejects missing descriptions, stale entries and mismatched package names. Validate changed skill packages with the available Skill Creator validator, run meaningful checks for changed helpers, and regenerate the sync inventory. Keep private execution records in their authorized workspace.
