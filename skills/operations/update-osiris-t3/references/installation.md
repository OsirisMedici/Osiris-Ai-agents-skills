# Installation facts and release traps

These are verified starting facts from 2026-12-12, subject to change. Rediscover live versions and capabilities on each invocation with `scripts/status.py --check-upstream`.

- **Fork and release branch:** `OsirisMedici/t3code` (upstream: `pingdotgg/t3code`). The canonical release branch is `osiris/live`, based on `v0.1.16-nightly.20261212.6106` at `64fe9a63cd58b36bf61ef950796c1a2f7fcfcbff`, with fork head `aa9dadb8dda367be2c544d896e0c64650d414460`.
- **Original local checkout to preserve:** `~/Desktop/t3code`. Never switch its branch, rewrite it, or run candidate builds inside it. Assemble candidate branches in an isolated temp clone or Boat.dev sandbox.
- **Mac desktop (`arm64`):** `/Applications/T3 Code (Nightly).app` (`com.t3tools.t3code`). Installed version is `0.1.16-nightly.20261212.6106003`, with `Contents/Resources/app-update.yml` pointed to `OsirisMedici/t3code` (`provider: github`, `releaseType: prerelease`, `channel: nightly`) so upstream `pingdotgg/t3code` nightlies do not overwrite Osiris's carried features.
- **Published GitHub Releases:** `OsirisMedici/t3code` publishes prereleases tagged `v<version>` (starting with `v0.1.16-nightly.20261210.6017005`) carrying `T3-Code-<version>-arm64.zip`, `nightly-mac.yml`, `SHA256SUMS`, and `manifest.json`.
- **Ocean (Boat.dev) build environment:** Heavy builds and test suites run on Ocean (`boat` CLI, disposable sandbox with pinned workspace dependencies), keeping CPU/RAM/disk load off the MacBook. Final macOS ad-hoc outer codesigning (`codesign --force --sign -`) and `ditto` archiving run locally on the MacBook.
- **State and backups:** Release artifacts, manifests, backups, and detached switchover logs live under `~/.local/state/t3-desktop-updates/<release-id>/`. Browser profiles, cookies, keychains, and `~/.t3/userdata` stay untouched across updates.

## December 12 Skills Copilot

Installed [Nightly 6106003](https://github.com/OsirisMedici/t3code/releases/tag/v0.1.16-nightly.20261212.6106003) on Mac arm64 (updating 6106002 with narrow-composer `@container/composer-surface` responsiveness, scroll fade mask, hover tooltips, and theme-safe `Review` pill contrast in `SkillsCopilot.tsx` + `ChatComposer.tsx`). The release keeps all six fork patches and the unchanged 6106001 server. Backup of 6106002 and the staged restart script live in `~/.local/state/t3-desktop-updates/20261212-release-6106003/`.

## December 12 prompt repair

Published [Nightly 6106001](https://github.com/OsirisMedici/t3code/releases/tag/v0.1.16-nightly.20261212.6106001). Check the installed bundle and running process separately. The local release folder is `~/.local/state/t3-desktop-updates/20261212-release-6106001/`. It holds the installer, signed app, manifest, test evidence and backup. The permanent checkout is `~/Desktop/projects/t3code-dev`. Its development branch includes independent unpublished work. Start public releases from the verified release branch and its upstream tag.

For the universal fallback, retain the Codex thread source mapping and both CLI version tests. Nightly 6106 supplies TextGeneration in layerLeaves. Use that shared instance and avoid a second registration in layerCore. The fork's original fallback and sanitizer commits are both needed when rebuilding from a clean upstream tag. Never test by replacing HOME or CFFIXED_USER_HOME on the Mac.

## Build, signing, and update-feed rules

1. **Version format for nightly channel:** `resolveDesktopUpdateChannel` / `isNightlyDesktopVersion` only classify a build as nightly when the version matches `^[^-+]+-nightly\.\d{8}\.\d+$`. Append a build suffix to the numeric counter (for example, `6017` -> `6017002`), never `+osiris...`, for Mac desktop versions.
2. **Fork update feed (`app-update.yml`):** Build with `T3CODE_DESKTOP_UPDATE_REPOSITORY=OsirisMedici/t3code` or update `Contents/Resources/app-update.yml` to `owner: OsirisMedici` / `repo: t3code` (`provider: github`, `releaseType: prerelease`, `channel: nightly`). Always verify `app-update.yml` before zipping or installing.
3. **Ad-hoc macOS signing without breaking ASAR integrity:** Never run `codesign --deep` over the whole app when reusing Apple-signed Electron frameworks. Keep `ElectronAsarIntegrity` matching `Resources/app.asar`, sign only the outer bundle with `codesign --force --sign - "T3 Code (Nightly).app"`, and verify with `codesign --verify --deep --strict`.
4. **Release assets for `OsirisMedici/t3code`:** Attach `T3-Code-<version>-arm64.zip` (archived with `ditto -c -k --sequesterRsrc --keepParent`), `nightly-mac.yml` (with base64 SHA-512, byte size, and `releaseDate`), `SHA256SUMS`, and `manifest.json`, published with `--prerelease`.
5. **Retiring merged patches:** Before dropping any patch from `patches.json`, verify the exact upstream source and behavior in the target release commit (as done for `whatsapp-browser-identity`, now superseded by upstream `chromeUserAgent` and `lowEntropyClientHints` in `apps/desktop/src/preview/BrowserSession.ts`). Move retired entries to `superseded_patches` instead of deleting history.
6. **Safe Mac switchover:** Check that no unrelated T3 agent turn is mid-flight before quitting `T3 Code (Nightly).app`. Back up the existing app bundle first, then use a detached switchover script with a short delay so the agent's final reply flushes before the host restarts.

## Private Skills Copilot changes on 15 December 2026

Check the Mac and the [6106009 handoff](~/.local/state/t3-desktop-updates/20261215-local-6106009/HANDOFF.md) before replacing Nightly. Local branches in `~/Desktop/projects/t3code-dev` add the 14-group menu (c81713ebdba6) and live chat edits, Manage and undo (fd5a34166834) on top of c052ff851dc3. These commits are local only. Check for equivalent behavior and carry forward both changes in that order when needed. Preserve the CLI and the private history under `~/.config/t3-skills`. Verify the existing 36 commands and 305 mappings plus Chief changes and a live agent-to-composer edit with undo. Verify the actual installed build before reporting activation. These changes have no published tag.
