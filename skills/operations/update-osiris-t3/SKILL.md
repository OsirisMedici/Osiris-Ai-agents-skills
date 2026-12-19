---
name: update-osiris-t3
description: "Rebase OsirisMedici/t3code onto a new upstream release preserving local fixes, publish a custom GitHub Release, and update the installed Mac Nightly app."
---

# Update Osiris T3

Produce **the newest published upstream release plus Osiris's active unmerged fixes**, publish it as a GitHub prerelease on `OsirisMedici/t3code`, stage or install the verified Mac Nightly app with its update feed pointed at the fork, and update the T3 skill inventory. Default to the `nightly` channel; honor an explicit version or `prepare only`. Creating or inspecting this skill is not an update request.

## 1. Establish live state

Read [the installation reference](references/installation.md) and [the patch registry](references/patches.json), plus the private local `osiris-t3/references/setup.json` when present. Run the read-only preflight:

```bash
python3 <skill-directory>/scripts/status.py --check-upstream --repo ~/Desktop/projects/t3code-dev
```

Verify separately:
- Latest published upstream nightly tag + commit from `pingdotgg/t3code` (never substitute unverified `main`).
- Latest published fork release + `osiris/live` commit on `OsirisMedici/t3code`.
- Installed `/Applications/T3 Code (Nightly).app` version, running server version, and `Contents/Resources/app-update.yml` target repo.
- If the latest published upstream tag already matches `last_upstream_release.tag` in `patches.json` and the installed app matches `last_fork_release.tag`, report up-to-date and stop cleanly without creating an Ocean sandbox.

## 2. Fast Ocean (Boat.dev) rebase, audit, and build

Keep `~/Desktop/projects/t3code-dev` (and `~/Desktop/t3code` if present) completely untouched on its current branch/working tree. Run all rebasing, dependency installs, verification, and bundle builds in a disposable **Ocean (Boat.dev)** `large` sandbox (`boat-dev` skill):

1. **Fast sandbox transfer (never upload a full repo clone):**
   - Create a disposable private sandbox: `BOAT_NO_UPDATE=1 boat new --name t3code-rebase-<build> --type large --no-env --ttl 14400 --json`.
   - Shallow-clone public `https://github.com/pingdotgg/t3code.git` inside Ocean (`--shallow-since` covering `last_upstream_release` and the new tag) and fetch both tags.
   - Locally export ONLY the tiny delta git bundle of `osiris/live` commits above `last_upstream_release.tag` (~4–6 MB), upload it via `boat files put`, and verify its SHA-256 inside Ocean.
2. **Tooling alignment:**
   - Install `vite-plus` (`curl -fsSL https://vite.plus | bash`), source `~/.config/vite-plus/env`, install the exact Node version in root `package.json` (`engines.node`, e.g. `26.14.0` via `nvm` so modern APIs like `Uint8Array.fromBase64` work), run `vp i`, and install Playwright Chromium (`./apps/server/node_modules/.bin/playwright-core install chromium`) for browser tests.
3. **Audit and rebase active patches:**
   - Start branch `osiris/live` from the exact commit of the chosen published upstream release tag.
   - Carry forward every active entry in `references/patches.json` (`patches` array). Never cherry-pick entries listed in `parked_experiments`.
   - Before retiring any patch as merged upstream, inspect the actual upstream source and regression behavior. Record retired patches under `superseded_patches` with proof.
   - Skip stale `i18n/translations/*.json` conflicts during cherry-picks; after all patches are applied, regenerate catalogs cleanly with `vp run --filter @t3tools/web i18n:generate` and `vp run --filter @t3tools/mobile i18n:generate`.
4. **Deterministic verification:**
   - Run `vp fmt` and `vp run check:changed` (covers format, `vp check` lint+typecheck, unused patches, GraphQL, HTML preview assets, `i18n:check`, Astro, `knip:check`, changed test files including Chromium browser tests, and React Compiler coverage). Fix every failure before building. Never run repo-wide full test suites unless asked.
5. **Production bundle build with official T3 Connect public config:**
   - Extract the 4 public T3 Connect build constants from the target upstream `T3-Code-<upstream>-arm64.zip` (`T3CODE_RELAY_URL`, `T3CODE_CLERK_PUBLISHABLE_KEY`, `T3CODE_CLERK_JWT_TEMPLATE`, `T3CODE_CLERK_CLI_OAUTH_CLIENT_ID`) so T3 Connect works identically to official Nightly.
   - Build inside Ocean with `vp run build:desktop:bundle` setting `APP_VERSION=<version>`, `VITE_RELEASE_CHANNEL=nightly`, `T3CODE_DESKTOP_UPDATE_REPOSITORY=OsirisMedici/t3code`, `T3CODE_WEB_SOURCEMAP=0`, and those 4 public Connect vars.
   - Tar `apps/desktop/dist-electron` and `apps/server/dist` (excluding `*.map`) plus export `osiris-live-<version>.bundle` (`<upstream_tag>..osiris/live`), download both to `~/.local/state/t3-desktop-updates/<release-id>/ocean-export/`, verify SHA-256 checksums, and **immediately stop the Ocean sandbox** (`boat stop <id>`).

## 3. Repack, verify, sign, and publish the fork release

- Use a nightly-compatible desktop version (`X.Y.Z-nightly.YYYYMMDD.<build>00N`, never `+osiris...`).
- Download the official upstream `T3-Code-<upstream>-arm64.zip` and `nightly-mac.yml` from `pingdotgg/t3code`, verify its byte size and SHA-512, and unpack it with `ditto -x -k` as the Apple-signed Electron + native arm64 addon base.
- Repack `Resources/app.asar` with `<skill-directory>/scripts/repack_asar.py` (preserves native addons and unpacked entries, updates `package.json`, recomputes `ElectronAsarIntegrity` in `Info.plist`, and points `Contents/Resources/app-update.yml` to `OsirisMedici/t3code`, `prerelease`, `nightly`).
- Verify all active feature markers (and absence of `parked_experiments`) with `<skill-directory>/scripts/verify_asar_markers.py`.
- Sign ONLY the outer `.app` bundle (`codesign --force --sign -`, never `--deep`), verify with `codesign --verify --deep --strict`, and smoke-test the packaged arm64 binary (`ELECTRON_RUN_AS_NODE=1 ".../Contents/MacOS/T3 Code (Nightly)" ".../Resources/app.asar/apps/server/dist/bin.mjs" --version`).
- Archive with `ditto -c -k --sequesterRsrc --keepParent` to `T3-Code-<version>-arm64.zip`, generate `nightly-mac.yml`, `SHA256SUMS`, and `manifest.json` under `~/.local/state/t3-desktop-updates/<release-id>/`.
- Import `osiris-live-<version>.bundle` cleanly without touching any checked-out working tree, push `osiris/live` and annotated tag `v<version>` to `OsirisMedici/t3code`, and publish a GitHub `--prerelease` attaching the zip, `nightly-mac.yml`, `SHA256SUMS`, and `manifest.json`.

## 4. Install safely and refresh the T3 skills

- Never touch `~/.t3/userdata`, browser profiles, or credentials. Always create a full `ditto` backup of the currently installed `/Applications/T3 Code (Nightly).app` under `<release-dir>/backup/` before any switchover.
- Never overwrite `/Applications/T3 Code (Nightly).app` in-place while the running Electron app is open. Always stage an executable `Restart Nightly.command` script that gracefully quits Nightly, waits for exit, atomically swaps `/Applications/T3 Code (Nightly).app`, verifies version + `codesign --verify --deep --strict` + `app-update.yml`, updates `setup.json`, and relaunches.
- Always check `t3_thread_list` across all projects (`statuses: ["running","starting","preparing","queued"]`) before triggering any restart:
  - If ANY other thread is active, or during an unattended scheduled check, **do not restart** — leave `Restart Nightly.command` staged and notify Osiris in plain English.
  - When Osiris asks to switch now and no blocking thread is mid-turn, launch `Restart Nightly.command` in a detached session (`start_new_session=True`, 4-second delay) so the final reply flushes cleanly before Nightly quits.
- Update `update-osiris-t3/references/patches.json`, `update-osiris-t3/references/installation.md`, and `osiris-t3/references/setup.json` (all Codex/Claude/Agents/Gemini skill links point to `~/.codex/skills/`).
- Report in plain, concise Chief voice: published GitHub Release link, carried vs retired features, verification summary, activation status (live vs staged `Restart Nightly.command`), and rollback backup link.
