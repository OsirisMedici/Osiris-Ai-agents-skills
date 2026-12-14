---
name: sweep
description: Run an end-of-day Sweep across MacBook memory and storage, Crucial X6, Hostinger VPS, Ocean, GitHub, Linear, Feedback and software updates. Show visual Before/After diagrams with exact projected space and honest RAM gains, ask once for approval, then execute and verify everything.
---

# Sweep (visual-first full-stack end-of-day & rescue)

Top-level end-of-day and rescue workflow so Osiris wakes up to a clean, fast, backed-up Mac with zero stranded code and zero walls of text:

- **MacBook — Deep Disk & Honest RAM:** finds the real multi-GB reclaimable wins on Pass 1 (old T3 update build staging, Chrome & T3 HTTP/Code caches without touching logins, duplicate clean clones, stale verified-pushed T3 worktrees, Bun/npm/Colima/Brew caches, rotated T3 logs/artifacts, plus optional deep clean), and reports **honest RAM math** (exact physical/swap breakdown, separating auto-reclaimable idle VMs/orphans from manual Chrome/T3 app refresh).
- **External SSD (`Crucial X6`):** verifies real mount (`diskutil info`, `df`), free space, ExFAT build/package bloat (`node_modules`, `.next`, `dist`, `.venv`, `target`), and archive receipts.
- **Hostinger VPS (`vps-1`, production & storage only):** runs `vps-storage-audit` read-only over Tailscale, checking RAM/swap, root capacity, Docker health, Coolify, and dev drift without disturbing live apps.
- **Ocean (`Boat.dev`):** checks `boat list --json` and `boat limits --json` for active/idle sandboxes, quota, and unexported work while protecting active chats.
- **Code & GitHub Sync:** audits every `~/Desktop/projects/*`, `~/Desktop/*` clone, and `~/.t3/worktrees/*/*` in parallel, detects stranded commits, flags secrets, and marks clean verified-pushed worktrees safe to prune.
- **Issues, PRs & Proof of Work:** syncs today's work across **Linear** (all software/dev work), **GitHub** (open PRs & canonical issues), and **Feedback by Scale** (client delivery/agency ops only) with real hosted visual proof screenshots.
- **Computer Freshness:** checks clean fast-forwards, `osiris-skills-sync` dry-run, `brew outdated`, cached macOS updates, and upstream T3 Code releases while protecting Osiris's custom `OsirisMedici/t3code` fork.

One approval covers the exact numbered plan shown (including stated fallbacks), never other folders, pushes, trackers, or future runs.

## Visual-first rule (default on every run)

Osiris reads Sweep at the end of a long day. **Never dump a block of text or long tables in chat.**
- **When T3 `html_render` is available (default):** render BOTH the Approval Plan AND the Final Verified Results as inline visual HTML dashboards via `scripts/render_visual.py` -> `html_preview` (Light mode, `width: 728`) -> `html_render` (`height: contentHeight`). Follow [references/visual-dashboard.md](references/visual-dashboard.md).
- **Do not restate the rendered visual in text.** Below the rendered card, write only 1-3 short plain lines: clickable links to the private `report.md` (full exact paths, SHAs, undo steps) or `receipt.md` + updated Linear/GitHub URLs, plus `ask_question` on the approval turn.
- **Plain-text fallback (only if `html_render` is absent):** 2-line verdict + 1 tiny table + 1 short numbered list (1 line per action) + link to `report.md`.
- **Plain honest numbers:** Always show **projected Mac SSD gain (`Before -> After` GiB & `+GB`)** AND **honest RAM gain** (never claim deleting files frees RAM; distinguish auto-reclaimable idle VMs/orphans from closing Chrome tabs / restarting T3 Code).

## 1. Single-wave parallel read-only inspection

Never mutate files, push commits, update trackers, kill processes, or upgrade packages during inspection. Save private receipts under `<workspace>/.private/sweep/<YYYY-MM-DD-HHMM>/` (gitignored).

Launch ALL read-only inspections in **one parallel wave**:
1. **MacBook RAM, Storage, Deep Reclaim & Git/Updates** (see [references/code-issues-and-updates.md](references/code-issues-and-updates.md)):
   ```bash
   OUT=".private/sweep/<YYYY-MM-DD-HHMM>"
   mkdir -p "$OUT"
   python3 ~/.codex/skills/sweep/scripts/snapshot.py --output "$OUT/before.json"
   python3 ~/.codex/skills/sweep/scripts/deep_reclaim_scan.py --active-antigravity-hash "<current-provider-hash>" --output "$OUT/reclaim.json"
   python3 ~/.codex/skills/sweep/scripts/workspace_audit.py --check-updates --output "$OUT/workspace.json"
   ```
   *(Run `storage_inventory.py` only if disk space is tight and `reclaim.json` did not explain the main consumers.)*
2. **Active T3 threads:** call `t3-code` `t3_thread_list` (`statuses: ["running","waiting","starting","queued","preparing"]` and `settled: false`) so active chats, their worktrees, and their Ocean sandboxes are always protected.
3. **Crucial X6** (see [references/storage-and-ssd.md](references/storage-and-ssd.md)): `diskutil info "/Volumes/Crucial X6"`, `df -h`, and quick `find` for ExFAT bloat (`node_modules`, `.next`, `dist`, `.venv`, `target`). Unplugged SSD is reported unavailable, not blocking.
4. **Hostinger VPS (`vps-1`)** (see [references/vps-and-ocean.md](references/vps-and-ocean.md)): resolve `osiris-vps` via Tailscale, run `df`, `free -h`, `swapon --show`, `docker system df`, `docker ps -a`, `systemctl is-active osiris-development.service`, and `~/.codex/skills/vps-storage-audit/scripts/audit.py` read-only.
5. **Ocean (`Boat.dev`)**: `BOAT_NO_UPDATE=1 boat list --json` and `BOAT_NO_UPDATE=1 boat limits --json`.
6. **Trackers & Proof of Work:** call Linear `list_issues` (`updatedAt: "-P3D"`) and cross-check open GitHub PRs from `workspace.json` (`open_github_prs`) for stale `Triage`/`Ideas` statuses, missing PR links, or missing visual proof screenshots (per `~/.config/osiris-agent-rules/linear-vs-feedback.md` and `always-include-images.md`). Check Feedback by Scale only if client delivery/agency ops tasks were touched today.

**Done when:** you have exact measured Disk + RAM numbers, deep multi-GB reclaim buckets (`safe` vs `optional`), unpushed commits, verified `safe_prune_candidate` worktrees, tracker/proof gaps, and protected active threads.

## 2. Classify candidates & write `report.md`

Classify every candidate clearly and write the full exact inventory (every folder path, SHA, size, and undo command) into `<out>/report.md` **before** asking for approval:
- **Keep / Protect:** running chats & their worktrees/sandboxes, Chrome profiles/logins/cookies/IndexedDB/LocalStorage, `~/.colima` if recently used, `~/.cache/whisper`, `~/Library/Application Support/Osiris` (WhatsApp/Vaultwarden), custom `OsirisMedici/t3code` fork, live VPS containers/Coolify, `status_unverified` worktrees, worktrees with nested `.git` repos or ignored private files, and dirty local repos.
- **Push / Sync to GitHub:** reviewed unpushed commits (push to safe feature or `checkpoint/<YYYY-MM-DD>` branch, never force-push or overwrite dirty `main`; scan diffs for secrets first).
- **Update Trackers with Proof:** Linear issues, GitHub PRs/canonical issues, and touched client Feedback tasks with exact commit/PR links and real hosted proof screenshots (flag `Missing visual proof` honestly if none exists yet).
- **Safe Space Reclaim (`safe` tier):** completed T3 desktop update staging (`~/.local/state/t3-desktop-updates/*`), Chrome & T3 HTTP/Code caches only (parent dirs & logins intact), duplicate clean clones (`~/Desktop/*`), clean verified-pushed T3 worktrees (`safe_prune_candidate: true`), Bun/npm/Colima-cache/Electron/Homebrew caches, rotated T3 logs, scratch & finished research browser artifacts.
- **Optional Deep Clean (`optional` tier, cannot be undone):** inactive Antigravity provider `brain/` step screenshots/outputs (always exclude active provider and keep `conversations/`), or other large verified-disposable hotspots from `reclaim.json`.
- **CLI / Machine Updates:** approved `brew upgrade` core CLIs (`gh`, `git`, `age`, `bird`), clean `git pull --ff-only`, and reported (never auto-installed) macOS or upstream T3 fork updates. Separate new `osiris-skills-sync` installs from updates.

## 3. Present visual approval plan & ask once

1. Build `<out>/plan.json`, run `render_visual.py --mode plan`, inspect `html_preview` (`appearance: "light"`, `width: 728`), and render inline via `html_render`.
2. Below the visual, post **1 short line** linking `<out>/report.md` and ask **once** with `ask_question`:
   - `(Recommended) Full clean + backups + trackers + CLI updates (1-N, ~XX GB)`
   - `Safe clean + backups + trackers + CLI updates (keeps optional deep items, ~XX GB)`
   - `Space cleanup only (~XX GB)`
   - `Skip all changes (report only)`

## 4. Execute approved actions (recheck before mutation)

Recheck each target immediately before mutating (active threads, git status/ignored/nested/stash/HEAD, mount identity, live Docker mounts):
- **GitHub pushes:** use `-c http.postBuffer=524288000 -c http.version=HTTP/1.1` on HTTPS pushes so multi-MB asset packs succeed on the first try. Verify every pushed ref independently with `git ls-remote origin <ref>`.
- **Linear / GitHub / Feedback:** save status/links/comments with real hosted proof images, then **read back** every updated issue/comment to confirm saved state.
- **Disk cleanup:** delete approved T3 staging folders only after GitHub backup verification; clear cache directory **contents** (`find <dir> -mindepth 1 -maxdepth 1 -exec rm -rf {} +`) preserving parent directories; remove approved worktrees via `git -C <parent> worktree remove <wt>` only after re-verifying clean + `0` ignored + `0` nested `.git` + exact SHA.
- **Homebrew upgrades:** run `brew upgrade <approved-formulae>` (respond `y` if Homebrew 7 prompts for confirmation) and verify upgraded versions. Never overwrite the custom T3 Code fork.
- **External SSD / VPS / Ocean:** follow [references/storage-and-ssd.md](references/storage-and-ssd.md) and [references/vps-and-ocean.md](references/vps-and-ocean.md) strictly.

## 5. Verify & show visual Before -> After results

Re-measure after I/O settles:
1. Run `snapshot.py --output <out>/after.json` and `workspace_audit.py --output <out>/workspace-after.json` and compute exact `statvfs`/`df` reclaimed bytes (`+XX.XX GB` / `+XX.XX GiB`), worktree delta, and live RAM/active thread status.
2. Save full verification details, SHAs, and undo notes to `<out>/receipt.md`.
3. Build `<out>/results.json`, run `render_visual.py --mode results`, verify with `html_preview`, and render inline via `html_render`.
4. Below the visual, output **2-4 short lines max** with clickable links to updated Linear issues, pushed GitHub branches, and `<out>/receipt.md` (honestly noting anything that cannot be undone or needs attention).

Leave no background cleaner, recurring schedule, or startup change unless explicitly approved.
