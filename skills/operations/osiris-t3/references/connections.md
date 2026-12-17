# Connect and authenticate T3 on Mac

## T3 Connect

Use the same T3 Connect account for host registration and the browser client (`https://app.t3.codes`). Its identity is independent of the paid Claude account; discover or confirm the existing T3 identity rather than assuming the addresses must match.

On a verified CLI, `t3 connect status --json` reports setup. Check `--help` for the installed CLI (`t3 up` / `t3 connect`). Setup can require the managed cloudflared relay client, user device approval, and a controlled server restart — prepare everything first and preserve active agents.

The hosted `app.t3.codes` client is the official client; unmerged fork UI changes require the Mac desktop app or a verified private endpoint serving the fork's bundled web client. Accessing local Mac threads remotely requires the Mac to be awake and online.

## Claude subscription

The intended account is `<claude-account-email>` (Claude Pro). Verify the email and subscription after CLI login before calling the provider connected.

The Mac uses `/opt/homebrew/bin/claude` with native `~/.claude` configuration and macOS Keychain access intact.

Run `claude auth status`. For authorized subscription login:

```bash
claude auth login --claudeai --email <claude-account-email>
```

Do not transfer OAuth files, cookies, or keychains between machines. Browser login does not authenticate the CLI. Subscription mode uses the paid plan; `--console` is separate API usage billing.

After login, verify the CLI reports the expected email and `loggedIn: true`, then refresh the provider in T3 and verify authenticated/ready.

The bundled Bun helper queries T3's live provider snapshot on Mac: `bun <skill>/scripts/provider.ts mac status`. `configure` updates the Scale provider through T3's settings RPC; use it only for an authorized setup action.
