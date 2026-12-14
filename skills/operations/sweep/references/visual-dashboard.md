# Visual Dashboard Output Contract (`render_visual.py`)

Use `scripts/render_visual.py` + T3 Code's `html_preview` + `html_render` for **every** `/sweep` Approval Plan and Final Results reply whenever `html_render` is available.

## Pipeline (always 3 fast calls)

1. Write `<out>/plan.json` (or `<out>/results.json`) and generate HTML:
   ```bash
   python3 ~/.codex/skills/sweep/scripts/render_visual.py --mode plan --input <out>/plan.json --output <out>/plan.html
   ```
2. Preview in Light mode at `width: 728` via `t3-code` `html_preview` (`appearance: "light"`) to get the exact `contentHeight` and confirm zero clipping/overflow.
3. Render inline via `t3-code` `html_render` with `height: <contentHeight>`.
4. **Do not restate the visual page in text.** Reply with only 1-3 short lines: clickable links to `report.md` (exact paths/SHAs before approval) or `receipt.md` + updated Linear/GitHub URLs, plus `ask_question` on the approval turn.

## `plan.json` schema (`--mode plan`)

```json
{
  "title": "Sweep Space & RAM Recovery Plan",
  "disk": {
    "capacity_gib": 228,
    "now_free_gib": 37.1,
    "after_safe_gib": 58.0,
    "after_deep_gib": 62.1,
    "badge": "+21.3 to +25.4 GB",
    "target_label": "~58-62 GiB",
    "safe_gain_label": "+21.3 GB",
    "deep_gain_label": "+25.4 GB"
  },
  "ram": {
    "title": "Mac RAM Reality (8 GB M2)",
    "badge": "Warn · 2.5G swap",
    "badge_kind": "warn",
    "auto_label": "Auto: +0 MB",
    "refresh_label": "+1.5-2.5 GB",
    "refresh_unit": "after app refresh",
    "bar_left": "Where your 8 GB RAM is right now",
    "bar_right": "7.53 GB used",
    "segments": [
      {"cls": "seg-sys", "pct": 28, "label": "macOS 2.2G"},
      {"cls": "seg-t3", "pct": 21, "label": "T3+Agents 1.6G"},
      {"cls": "seg-chrome", "pct": 13, "label": "Chrome 0.9G"},
      {"cls": "seg-comp", "pct": 38, "label": "Compressed 3.0G"}
    ],
    "callout": "File cleanup frees disk, not RAM. Close extra Chrome tabs and restart T3 after active chats finish to reclaim +1.5-2.5 GB RAM."
  },
  "surfaces": [
    {"name": "Mac Disk", "status": "Healthy", "status_kind": "ok", "value": "37 GiB free", "sub": "+25.4 GB reclaimable"},
    {"name": "Crucial X6", "status": "Healthy", "status_kind": "ok", "value": "531 GiB free", "sub": "0 bloat dirs"},
    {"name": "VPS (vps-1)", "status": "Healthy", "status_kind": "ok", "value": "209 GiB free", "sub": "101/101 up · Coolify OK"},
    {"name": "Ocean", "status": "Healthy", "status_kind": "ok", "value": "435h left", "sub": "2 idle previews kept"},
    {"name": "GitHub", "status": "2 pushes", "status_kind": "warn", "value": "2 commits", "sub": "workspace + app-repo"},
    {"name": "Linear", "status": "2 stale", "status_kind": "warn", "value": "ENG-101, 102", "sub": "Link today's PRs"}
  ],
  "reclaim_heading": "Where the +25.4 GB Comes From (Actions #4-#8)",
  "reclaim_items": [
    {"number": 4, "title": "Old T3 update build staging", "sub": "4 completed folders · already on GitHub", "gb": 8.9, "tier": "safe"},
    {"number": 8, "title": "Optional: Old Antigravity brain media", "sub": "Past step screenshots (keeps chat history)", "gb": 4.1, "tier": "optional"}
  ],
  "other_heading": "GitHub Backups, Linear Sync & Updates",
  "other_meta": "VPS, Crucial X6 & Ocean healthy",
  "other_actions": [
    {"number": 1, "tag": "Push", "title": "Workspace kit commit", "sub": "Push abc1234 to checkpoint branch"},
    {"number": 3, "tag": "Linear", "title": "ENG-101 & ENG-102", "sub": "Triage -> In Review + proof images"}
  ],
  "protected": [
    {"label": "Running MCP chat + worktree", "live": true},
    "Chrome logins, cookies & profiles",
    "~/.colima VM · Whisper models · Ocean · VPS"
  ]
}
```

## `results.json` schema (`--mode results`)

```json
{
  "title": "Sweep Completed (+24.73 GB freed)",
  "gain": {"label": "Verified Mac SSD Gain", "badge": "9 / 9 Done", "headline": "+24.73 GB", "unit": "(+23.03 GiB)", "sub": "Free space jumped from 37.1 GiB -> 60.1 GiB (69% used)."},
  "verdict": {"label": "Bedtime Verdict", "kind": "warn", "badge": "1 Chat Active", "headline": "Keep Mac awake briefly", "sub": "MCP Connections is still running."},
  "ssd_bar": {"capacity_gib": 228, "before_free_gib": 37.1, "after_free_gib": 60.1, "before_label": "Before", "after_label": "After"},
  "outcomes": [
    {"title": "GitHub Backups", "badge": "Verified", "value": "2 branches pushed", "items": ["workspace abc1234 -> checkpoint/2026-12-14"]},
    {"title": "Linear Trackers", "badge": "Read Back", "value": "3 issues synced", "items": ["ENG-101 -> In Review (PR #42 + proof)"]},
    {"title": "Mac Cleanup", "badge": "Measured", "value": "+24.73 GB freed", "items": ["12 clean T3 worktrees (30 -> 18)"]},
    {"title": "Tools & Surfaces", "badge": "Healthy", "value": "4 CLIs upgraded", "items": ["gh 2.107 · git 2.56 · age 1.4 · bird 0.208"]}
  ],
  "ram_next_title": "Next step for +1.5-2.5 GB RAM",
  "ram_next_steps": ["1. Let MCP chat finish", "2. Close idle Chrome tabs", "3. Quit & reopen T3 Code"]
}
```
