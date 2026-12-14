---
name: ship-live
description: Deploy finished code through Osiris's VPS/Coolify release system to the official app and verify the team's live experience. Use when Osiris says "ship live", "deploy to the official app", or asks to release completed work to an existing production app.
---

# Ship live

Turn the finished work in the current chat into a verified release on the app's existing official URL. The team should open its usual app and use the new behavior with its existing access.

`$ship-live` is the reusable command. Infer the app and intended changes from the current chat and owning repository. Creating or editing this skill does not itself invoke a deployment.

Use Osiris's existing VPS/Coolify system as the default release route. Resolve the app's actual Coolify resource and production promotion path from its owning project and current host/provider state. An explicit project-specific release route takes precedence.

## Authorization and scope

A user request to ship live authorizes the ordinary release steps for the identified work: scoped commits, pushes, a PR and merge when the project's release process requires them, production deployment, and the documented service restart or promotion needed to activate that release. Proceed without asking for the same deployment permission again. Automatic discovery of this skill alone grants no production permission.

Respect branch protection, required checks, release locks, and approval controls. Ask a focused native question only when discovery cannot resolve the intended release or when an additional action needs authorization. Complete independent preparation first and show the concrete action needing approval.

Keep existing team access and security settings. "Everybody can use it" means the intended team through the established access model. Expanding permissions, making private data public, customer messaging, destructive data changes, new paid infrastructure, and unrelated releases need their own authorization.

## 1. Establish the release

- Read applicable project instructions and deployment documentation. Inspect Git status, the actual diff, branch, remotes, and any linked PR or task. Include finished task changes that are still uncommitted; preserve unrelated work. If the branch also contains unrelated commits, use an isolated release branch or worktree containing only the intended changes.
- Resolve the owning source repository, official app URL, production project or service, host, and established release method. In ScaleHQ, consult its registry for source ownership, then verify against current provider or host state. An issue tracker, old deployment file, or preview URL does not establish the live target.
- Identify the current production revision or artifact and its rollback route. Compare it with the intended release so another person's deployed work is preserved. If the intended version is already live, verify its behavior and report that result without deploying again.
- Resolve a genuinely ambiguous app, target, or change set with a native question. Ask only for information that inspection cannot establish.

Before mutation, give a short update naming the app, official URL, intended user-visible change, and release method. This is a progress update, not another approval request.

## 2. Prepare the exact version

- Run the project's required release checks and checks appropriate to the changed behavior. Reuse valid results for the same source revision and relevant environment. Resolve failures caused by this release; report a blocking failure rather than bypassing it.
- When build and testing chats already own the work, consume their source, candidate and validation receipts. Release only a frozen revision with its matching assets and required backend components. Keep dirty working source, built browser assets, image digests and live revisions distinct; a mixed-source preview is not the release candidate. Preserve the existing source owner rather than editing its active checkout concurrently.
- Before JS/TS tooling work, read `~/.config/osiris-agent-rules/javascript-tooling.md` and use Bun as directed. Build and deploy through the app's established production release process.
- Inspect any changed configuration, database migrations, workers, scheduled jobs, or feature flags needed for the behavior. Apply documented compatible release steps within the authorized scope. Prepare recovery for affected data when required by the project's process. Stop for approval before a destructive or incompatible migration that the user has not authorized.
- Commit and push only the intended work when the release process requires it. Use the project's PR and merge process, wait for required checks and reviews, and resolve release-related findings. Honor approvals without bypasses or force-pushing shared branches.

This step is complete when the checked source revision or immutable artifact is identified and ready for the established production process.

## 3. Deploy and follow through

Discover relevant purpose-built tools first. Use the existing Coolify API, supported CLI or documented host helper for this target. Reuse registered authentication without exposing credentials. Use GitHub for source, review and required checks; a Git push or hosted Actions result does not replace the Coolify release. Preserve the established hosting arrangement and isolation.

### Coolify release path

- Verify the Coolify instance, project, environment and application/service identifiers, source revision or immutable image, destination host, official domain and current deployment. Record the current working image and compatible rollback route before activation.
- Follow the topology actually in use. If Coolify builds artifacts inside an isolated guest and a guarded host operator promotes them, complete both stages and verify the same digest across build, export/import and production. If Coolify owns the live service, follow its deployment through healthy activation. A successful guest verifier is only build evidence. Keep the existing boundary around production Docker, databases, credentials, mounts, networks and resource limits.
- Deploy the exact checked version, including required app/Foundation, worker and compatible migration components. Retain original data, authentication, provider configuration and sending-off flags where required. Do not apply historical bootstrap/cutover scripts as incremental migrations.
- Follow the Coolify deployment/activity logs to a terminal result, then verify the actual production process/image and official URL. Treat an accepted deploy request, built image or queued activity as intermediate. Use the documented rollback/promotion mechanism if recovery is needed; do not switch to an ad hoc deployment route to bypass a failed gate.

Deploy the prepared version through that route. A push, merge, uploaded build, or green build job is an intermediate result. Follow the release through production promotion or service activation, including any required backend and worker components. Wait for a terminal deployment result and inspect failures while keeping the user informed of meaningful changes.

Check for another release before promotion. If production has moved since preparation, reconcile the intended changes with the newer version and revalidate before proceeding. Do not overwrite it blindly.

On failure, inspect the cause before retrying. Correct release-related problems within scope. If this release causes a regression, use the established compatible rollback to the recorded working version when available, then verify recovery. A rollback restores service but leaves the requested release incomplete. Stop repeated attempts when the same failure remains unresolved or continuing needs new authorization.

## 4. Verify the team's live experience

- Confirm the official URL serves the intended revision or artifact using provider deployment metadata, running image identity, a version endpoint, or comparable runtime evidence. A successful HTTP response alone cannot identify the release.
- Exercise the changed workflow on the official app. For UI changes, inspect the rendered result and affected interaction in the in-app Browser (background/off-screen tabs or headless verification are fine — do not require a visible Browser panel), using its persistent Default profile as directed by `~/.config/osiris-agent-rules/t3-browser-profiles.md` when applicable.
- When the user has assigned a dedicated testing chat, keep that chat as the sole Browser operator. Publish the exact official URL, source/image digest and readiness receipt in the agreed shared release artifact. Reuse matching browser test evidence from that owner; do not open a competing Browser session or infer a UI pass from backend checks. Respect the current chat communication contract.
- Check normal team access with an available authorized member session or supported permission inspection. Preserve authentication. Use sanctioned test records or reversible test actions for writes, and keep external sends outside smoke tests unless separately authorized.
- Check relevant service health and errors after activation. For stateful changes, verify the backend result as well as the screen. Confirm required flags and dependencies make the shipped behavior available to its intended audience.

Distinguish what was observed from what remains unverified. If authentication, browser policy, missing access, or unavailable runtime evidence blocks a check, report the precise limit. Continue independent checks, but do not claim that everyone can use the feature based only on deployment status.

## Handoff

Finish with the official app link, what the team can now do, the deployed revision or release identifier, what you verified, and a short way to try the change. State any remaining limitation or rollback plainly. Claim a verified live release only when the production identity and changed behavior have both been checked.

Keep useful non-secret release evidence in the project's existing deployment notes when appropriate. If the deployment route was missing or stale, record the verified source, target, release method, and recovery route there for the next run. Preserve existing task and issue links; skill invocation alone does not authorize messages or task-status changes.
