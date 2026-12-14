# Raven on Boat.dev

## Find the right source

- Raven CRM is `OsirisMedici/raven`. The separate `raven-ai` repository is relevant only for work on that product or an explicitly scoped integration.
- For Scale Ecosystem Dev and Demo, read the active tracking issue, the linked Feedback task record, and the current ecosystem handoff doc at the selected source. Fetch the current base and check any release information against the live build before relying on it.
- Use the owning checkout's repository instructions and the Bun version from the chosen revision. The trial used Bun 1.4.4 and PostgreSQL 16. Keep both locks. Review the declared submodule pins and approved source needed for the chosen build. The trial packaged the pinned Scale App Foundation client and license. It did not transfer a full nested checkout or inject a private GitHub token.

## Build and verify

- Use a fresh synthetic PostgreSQL store with a restricted app role. If testing the same-app Demo gateway, give the guest worker separate synthetic CRM, Feedback, media and scheduling state. Keep inline workers, sends, paid calls and provider credentials off. The general release topology is documented in `deploy/ecosystem/README.md`. Use the local-only equivalent in the sandbox.
- Follow the repository's build and CI steps, including any separate email editor build and Feedback assets the selected revision needs. Use the compiled UI with Raven's `APP_STABLE_UI` route when available. In the trial the development route returned an empty response and the compiled app worked. Verify the HTML identity, normal sign-in, and a visible save and reload using disposable data.
- For Ecosystem changes, check the same feature in Dev and Demo. Start Demo signed out and through the Raven workspace switcher. Verify independent guest edits, reset, provider simulation, and denial of cross-workspace data reads. For provisioning, use a synthetic client and verify selected features are applied while existing client config survives a repeat apply.
- Exclude any live client routing-plan JSON files before transferring source to a sandbox. At that revision `tests/slack-lead-alert-parity.test.ts` referenced it. Check the dependency in the current source. If it still exists, use a schema-compatible synthetic fixture when within scope or disclose the affected checks. Report a reduced test or typecheck run as reduced.
- Boat is for development and acceptance. The official Demo is the app's configured `/demo` route in the Raven app with a separate guest session and synthetic data. An authorized production release uses Raven's existing release workflow and exact verified GitHub source. After release, verify the official URL and the signed-in entry separately from the Boat preview.

Check the workspace's prior Boat trial receipt when available.
