---
name: osiris-t3
description: Guide Osiris through his custom Mac T3 setup, using Ocean (Boat.dev) for dev, connecting Claude/providers, T3 Connect, and updating his OsirisMedici/t3code fork. Use when he asks how to use or maintain his T3 setup or builds.
---

# Osiris T3

Make the next action obvious. Osiris uses T3 Code on his MacBook as the product; Antigravity (Gemini), Claude, and Codex are providers inside it.

## Everyday rule (zero-overlap stack)

- **MacBook (T3 Desktop):** Runs T3 Code (`T3 Code (Nightly).app`) as the light controller — chats, coordination, GitHub auth/pushes, MCP/API reads, local macOS tools, and local Writer work.
- **Ocean (Boat.dev):** Runs all coding, dependency installs, builds, tests, and dev previews (`boat-dev` skill).
- **GitHub:** Single source of truth for tracked code.
- **Hostinger VPS (`vps-1`):** Live production deployments, databases, and storage **only** — never use the VPS as a T3 dev host, and do not sync or modify T3 dev settings/agents on the VPS unless Osiris explicitly asks.

Start with the user's intent. If missing, ask one small question: **connect/sign in, settings, or update?** Fill paths and current versions from discovery rather than asking Osiris. Explain the immediate choice in a few sentences, then do authorized work.

When present, read the private local `references/setup.json` (kept off the public repo) for configured Mac identities and paths. Otherwise discover them through T3 tools or the CLI. Treat its observations as dated; check current state before acting.

## Connect or sign in

Read [connections.md](references/connections.md) for T3 Connect and provider auth. Check live status before requesting a login. Use the paid Scale Claude subscription rather than creating API billing. Browser sign-in, Claude CLI sign-in and T3 Connect sign-in are separate.

Use the in-app Browser for agent browser work, following the host's profile rules and any explicit current user browser preference. Announce before taking over a screen and release it promptly. Prefer account approval links the user can open themselves. Credentials stay in the provider's supported credential store. Use a private secret tool if a returned code must be provided to the agent.

## Update my custom T3

For an update or fork-release request, read and run the installed `update-osiris-t3` skill. Supply the current setup and latest manifest from the private local `references/setup.json` when present. Preserve every active unmerged feature recorded in `update-osiris-t3/references/patches.json` on the `osiris/live` release branch, retiring a patch only after checking upstream source confirms it landed.

Run heavy builds and tests in Ocean (Boat.dev), publish the signed Mac arm64 artifact + `nightly-mac.yml` + `SHA256SUMS` + `manifest.json` as a GitHub prerelease on `OsirisMedici/t3code`, keep `app-update.yml` pointed at `OsirisMedici/t3code` so official upstream updates do not overwrite carried fixes, and preserve `~/Desktop/t3code`, browser profiles, and `~/.t3/userdata`.

When asked only to explain the setup, explain it. Creating or invoking this guide is not by itself permission to update, restart or migrate anything.

## Hand back

Give Osiris the next action and a short verified status. Distinguish installed, configured, authenticated and actually tested. Keep pending account approval or restart work explicit. Keep secrets and temporary authorization links out of this skill.
