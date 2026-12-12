---
name: osiris-skills-sync
description: Install and update skills from Osiris's GitHub skills library and push reviewed local skill additions or updates. Use when syncing curated team packs like team-best across Claude Code, Codex, and Cursor, syncing across computers, or publishing skills to the Osiris AI Skills repo.
---

# Sync Osiris's skills

Run [scripts/sync.py](scripts/sync.py) with Python 3.9 or later and Git. It reads the public `OsirisMedici/Osiris-Ai-agents-skills` repository. Pulling requires no GitHub account.

## Install or update a team pack

For Claude Code, Codex, and Cursor, install the curated `team-best` pack with:

```sh
python3 scripts/sync.py --pack team-best --agents auto --apply
```

- `--agents auto` detects installed Claude Code (`~/.claude/skills`), Codex (`${CODEX_HOME:-~/.codex}/skills`), and Cursor (`~/.cursor/skills`) directories. Use `--agents all` to install to all three or `--agents claude,cursor` to pick specific tools.
- `--pack team-best` installs only the curated pack and pins `team-best` in `.osiris-skills-sync/config.json`, so future `--apply` updates stay scoped to that pack. Pass `--all-skills` to clear the pin and sync the full library.
- Run `--list-packs` to inspect available packs.

## Sync the full library or publish changes

By default, running `sync.py` with no `--agents` flag targets `${CODEX_HOME:-$HOME/.codex}/skills`; pass `--skills-dir` for a different directory. Pushing requires GitHub write access, a configured Git author, and Gitleaks 8.19 or later.

1. Run the script with no flags to preview missing packages, available updates, differing packages, and local candidates. Add `--apply` for a pull-only sync.
2. For a push or two-way sync, review the local package files and the delta against GitHub. Follow the repository's [publication rules](https://github.com/OsirisMedici/Osiris-Ai-agents-skills/blob/main/AGENTS.md). Collect custom or deliberately adapted packages, preserve attribution, and leave system, plugin, and unrelated upstream collections out. Remove client/account data, private IDs, credentials, exports, and machine-specific records in a separate source directory when needed. A scanner cannot make that editorial decision. Keep existing sanitized public variants unless a reviewed change can be applied to them.
3. Once the user has authorized the push and the package is reviewed, run `--apply --publish NAME` for an existing package or `--apply --publish NAME:CATEGORY` for a new one. Repeat `--publish` for each reviewed package. Use `--source-dir PATH` when publishing curated copies. The helper pulls the current main, scans the publication batch, commits and pushes it, and syncs the local skill directory. An advanced remote rejects the push. Recheck the delta against the new head before retrying.
4. Report the verified revision, target directories, installs, upgrades, and variants. Each updated copy is backed up under `.osiris-skills-sync/backups`. Pre-existing differing copies are reported as variants and left untouched.
