---
name: update-osiris-t3
description: "Rebase OsirisMedici/t3code onto a new upstream release preserving local fixes, publish a custom GitHub Release, and update the installed Mac Nightly app."
---

# Update Osiris T3

Produce **the newest published upstream release plus Osiris's unmerged fixes**, publish it as a GitHub prerelease on `OsirisMedici/t3code`, install the verified Mac Nightly app with its update feed pointed at the fork, and update the T3 skill inventory. Default to the `nightly` channel; honor an explicit version or `prepare only`. Creating or inspecting this skill is not an update request.

## 1. Establish live state

Read [the installation reference](references/installation.md) and [the patch registry](references/patches.json), plus the private local `osiris-t3/references/setup.json` when present. Run the read-only preflight:

```bash
python3 <skill-directory>/scripts/status.py --check-upstream --repo ~/Desktop/t3code
```

Verify separately:
- Latest published upstream nightly tag + commit from `pingdotgg/t3code` (never substitute unverified `main`).
- Latest published fork release + `osiris/live` commit on `OsirisMedici/t3code`.
- Installed `/Applications/T3 Code (Nightly).app` version and `Contents/Resources/app-update.yml` target repo.

## 2. Assemble `osiris/live` and verify patches

- Preserve `~/Desktop/t3code` untouched. Assemble the candidate in an isolated temp clone or Boat.dev sandbox.
- Start from the exact commit of the chosen published upstream release tag.
- Re-apply every active entry in `references/patches.json` cleanly onto `osiris/live`.
- Before dropping any patch as "merged upstream," inspect the actual upstream source and regression behavior. Record retired patches under `superseded_patches`.
- Run focused tests and heavy builds in **Ocean (Boat.dev)** (`boat` CLI + `boat-dev` skill) rather than overloading the MacBook. Follow the repo's `AGENTS.md` (focused tests, no repo-wide suites).

## 3. Package, sign, and publish the fork release

- Use a nightly-compatible desktop version (`X.Y.Z-nightly.YYYYMMDD.<build>00N`, never `+osiris...`).
- Ensure `Contents/Resources/app-update.yml` points to `owner: OsirisMedici`, `repo: t3code`, `provider: github`, `releaseType: prerelease`, `channel: nightly` so official upstream nightlies do not overwrite Osiris's features.
- Verify patch markers inside `Resources/app.asar`, keep `ElectronAsarIntegrity` intact, sign the outer `.app` bundle (`codesign --force --sign -`), and confirm `codesign --verify --deep --strict`.
- Archive with `ditto -c -k --sequesterRsrc --keepParent` to `T3-Code-<version>-arm64.zip`, then generate `nightly-mac.yml` (base64 SHA-512, byte size, `releaseDate`), `SHA256SUMS`, and `manifest.json` under `~/.local/state/t3-desktop-updates/<release-id>/`.
- Push `osiris/live` and annotated tag `v<version>` to `OsirisMedici/t3code`, then publish a GitHub `--prerelease` attaching the zip, `nightly-mac.yml`, `SHA256SUMS`, and `manifest.json`.

## 4. Install safely and refresh the T3 skills

- Never touch `~/.t3/userdata`, browser profiles, or credentials. Keep a full backup of the previous `/Applications/T3 Code (Nightly).app` for rollback.
- Check for active agent turns before restarting `T3 Code (Nightly).app`. When restarting the host running this agent, stage a detached switchover script with a short delay or hand Osiris a single command if unrelated turns are active.
- Update `update-osiris-t3/references/patches.json`, `update-osiris-t3/references/installation.md`, and `osiris-t3/references/setup.json` with the new release tag, commits, manifest path, and any newly added or retired patches, and keep Codex/Claude/Agents/Antigravity skill directories in sync.
- Report: published GitHub Release URL, upstream base + `osiris/live` SHA, carried and retired features, installed app version and `app-update.yml` verification, and rollback path.
