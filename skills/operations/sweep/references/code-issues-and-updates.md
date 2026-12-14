# Memory, GitHub Code Sync, Issue Proof & Machine Freshness

Read alongside [SKILL.md](../SKILL.md) during every `sweep` run so the MacBook and active workstreams are clean, backed up, and ready for the next morning.

## 1. Memory check (RAM + Agent memory/rules)

### System RAM & processes
Run `snapshot.py` and `workspace_audit.py`, then diagnose:
- **Pressure & swap:** report memory pressure level (`normal` / `warn` / `critical`), swap used, active swap-in/swap-out MB/s, and compressed memory.
- **Process groups:** inspect summed RSS for heavy categories (`Colima/qemu`, `Docker`, `node/bun/dev servers`, `Electron/T3`, `Chrome`, `Python/Rust builds`). Never print full command arguments (secrets risk).
- **Reclaim candidates:** idle local VMs (`colima stop`), orphaned dev servers or preview tunnels not tied to an active chat, crashed/idle headless browser instances, and user-approved heavy idle apps.
- **Always preserve:** personal Chrome, Handy, MonitorControl, Raycast, active T3/Codex chats, WhatsApp/Vaultwarden, and active build/test processes.

### Agent memory, rules & skill symlinks
- Check `~/.codex/memories/` total size, `MEMORY.md` / `raw_memories.md` freshness, and git status (do not blindly prune memory files; flag bloat or stale drift only).
- Check `~/.config/osiris-agent-rules/` and verify provider mirrors (`~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`) exist and are current.
- Check skill symlink parity across `~/.codex/skills` (canonical), `~/.agents/skills`, and `~/.claude/skills` — flag broken symlinks or accidental duplicate copies.

## 2. Push all code to GitHub (zero stranded work)

Audit every checkout under `~/Desktop/projects/*`, every T3 worktree under `~/.t3/worktrees/*/*`, and any Ocean (`Boat.dev`) sandbox that holds unexported diffs or commits.

### Classification per repo / worktree
- **Clean & synced:** `ahead == 0`, `behind == 0`, no dirty files or stashes. No push needed.
- **Clean & behind `origin`:** candidate for `git pull --ff-only` during the machine-update phase.
- **Ahead (unpushed commits):** review commits (`git log --stat @{u}..HEAD`), scan for secrets/generated bloat, and include an explicit push in the approval plan.
- **Dirty (staged, unstaged, untracked, or stashed):**
  1. Distinguish active in-flight chats (do not disturb another running thread's live edits; mark as `active-chat — skipped`).
  2. Review exact paths. Never commit secrets, `.env*`, credentials, keys, database dumps, browser profiles, `node_modules`, build caches, or `.DS_Store`.
  3. Commit reviewed source/docs/lockfiles onto the existing non-deploying feature branch, or onto a dedicated safe checkpoint branch (`checkpoint/<YYYY-MM-DD>`) if the current branch is protected, diverged, detached, or triggers production deployment on push.
- **Failed or partial checks:** `status_unverified` means keep the folder, even if the count is zero. The fallback can find edits in the parent but skips nested repositories. Explain “I couldn't check everything inside this folder, so I left it alone.” Never infer safety from missing output, failed commands, unavailable GitHub history or a saved branch alone.
- **Stale / merged T3 worktree:** propose `git worktree remove` only after verifying its HEAD commit is pushed or merged on GitHub and no active T3 thread owns it. Check ignored files, untracked work, open files, stashes, and each nested repository separately. If private reports, drafts, local-only changes or unverified data would disappear, keep the folder. Name the project, branch, exact path, verified version and how to recreate the copy. Repeat these checks just before removal.

### Hard safety rules
- Follow `daily-checkpoint` and `wrap-up-and-push` boundaries: **never** force-push, rewrite shared history, delete unbacked dirty files, or silently push to `main` / auto-deploying branches unless that exact promotion is listed and approved in the plan.
- After every push, verify the exact remote SHA independently via `git ls-remote origin <ref>`.
- For Ocean sandboxes with unexported work, export verified diffs/bundles to the owning controller checkout and push to GitHub before approving sandbox stop/removal.

## 3. Issues, PRs & proof of work

Follow `~/.config/osiris-agent-rules/linear-vs-feedback.md` and `~/.config/osiris-agent-rules/always-include-images.md`:

| Work type | Owning tracker | Required overnight hygiene |
| --- | --- | --- |
| Software, product, bugs, refactors, infra, tooling | **Linear** (`linear` MCP) | Verify issue exists & status is accurate, GitHub PR/commit SHA is linked, and a concise progress comment with real proof screenshots is posted. Never create mirror GitHub issue repos. |
| Active PRs & already-open canonical GitHub issues | **GitHub** (`gh` CLI / MCP) | Verify PR body/comments and any historical owning GitHub issue have up-to-date progress, commit SHA, test receipts, checklists, and hosted proof images (follow `issue-work-log` & `leaving-pr-comments`). |
| Client delivery & agency ops | **Feedback by Scale** | For client tasks worked on today, verify accurate status and concise proof-of-work comments (check task UUIDs/versions and read back saved state). |

### Proof-of-work rules
- Every UI, visual, layout, or browser-verified change **must** have real captured proof screenshots attached or hosted via permanent remote URLs (never broken local paths, never fabricated images).
- When a screenshot proves a live/preview page, place a direct clickable URL to that exact page immediately after the image.
- Keep acceptance checklists honest: check off only items backed by verified evidence; leave incomplete items open.
- If a touched UI change has **no** captured screenshot yet, do not silently omit proof — flag it clearly in the approval plan as `Missing visual proof` so Osiris can approve capturing or deferring it.
- Read back every updated Linear issue, GitHub comment/PR, or Feedback task after writing to confirm text and attachments saved cleanly.

## 4. Everything up to date on this computer

Keep the MacBook clean, current, and ready for the next morning without breaking custom setups:

- **Tracked repos:** fast-forward clean controller repos (`~/Desktop/projects/*`) that are behind `origin` (`git pull --ff-only`). Never pull over dirty changes.
- **Skills:** read the full `osiris-skills-sync` preview. “Missing” means a new install on apply, even if the audit shows zero under “install”. Name installs, updates, link repairs and any publication separately. Recheck the preview against the approved list before applying. If the command would also install unapproved packages, use a supported narrower option or skip that operation. Verify the installed files, retained local edits and provider links afterward.
- **Dev CLIs & Homebrew:** check `brew outdated --json=v2` and core tool versions (`bun`, `gh`, `boat`, `tailscale`, `git`). Upgrade only explicitly approved formulae/casks; avoid upgrading active runtimes mid-workstream unless approved.
- **macOS updates:** check `softwareupdate -l` read-only and report pending OS updates. Never trigger an unattended reboot or OS install unless explicitly approved.
- **T3 Code fork protection:** Osiris runs a custom `OsirisMedici/t3code` fork (see `update-osiris-t3`). Report if upstream has a newer release, but **never** auto-update T3 Code via generic updaters that drop unmerged local patches.
- **Clean slate:** close only approved stale local port-forwards/preview tunnels, idle VMs, and verified-pushed stale worktrees so the next morning starts fast and uncluttered.
