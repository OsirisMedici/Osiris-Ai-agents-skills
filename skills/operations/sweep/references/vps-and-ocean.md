# VPS & Ocean inspection and safety rules

Read alongside [SKILL.md](../SKILL.md) whenever `sweep` includes a production VPS or Ocean (`Boat.dev`).

## Production VPS — deployment & storage only

1. **Connect safely:** Resolve the VPS host over private Tailscale (`tailscale ip -4 <vps-tailscale-host>`). Connect with the configured operator account and dedicated SSH key using `BatchMode=yes`, `IdentitiesOnly=yes`, `StrictHostKeyChecking=yes`, and multiplexing disabled. Verify the expected remote hostname before running any command.
2. **Audit read-only:** Run `vps-storage-audit/scripts/audit.py` via `sudo -n python3 -`, plus `df -B1 /`, `swapon --show`, `free -h`, `sudo -n docker system df`, `sudo -n docker ps -a`, and live Docker mount/systemd checks.
3. **Check live dependencies before proposing any deletion:**
   - Inspect all container bind mounts (`docker inspect` on `docker ps -aq`) and `/etc/systemd/system/*.service`.
   - Always protect live production containers, named volumes, production app directories, shared databases/backups, active worker binaries/services, and the release/Coolify runtime guest.
   - Do not delete active swap files while swap is in use (`swapon --show`).
4. **Dev drift candidates to flag:**
   - Docker build cache, exited rollback containers, and unused images/anonymous volumes (inspect named volumes before pruning).
   - Dev checkouts, worktrees, or browser/agent runtimes left on the production host.
   - Dev checkouts, caches, and preview containers inside a development guest (keep release/Coolify containers running; follow with `fstrim` to shrink sparse backing files).
5. **Archive before delete:** Stream durable/unverified folders via `tar | zstd` over SSH into `age` encrypted archives on the external archive drive using the Mac's existing recovery identity (never printed or copied to the drive). Verify SHA-256 + full decryption + `tar -tf` readback before deleting the VPS source, and save `README.md`, `verification.json`, `cleanup-receipt.json`, and a `.command` restore script.

## Ocean (`Boat.dev`) — development & builds

1. **Audit read-only:** Run `BOAT_NO_UPDATE=1 boat list --json` and `BOAT_NO_UPDATE=1 boat limits --json`.
2. **Identify candidates:**
   - Running sandboxes with no active T3 thread or owner (check `t3_thread_list` for running/waiting threads first).
   - Stopped sandboxes holding disk/snapshot quota that are past their task or already pushed to GitHub.
   - Leftover local port-forwards or Tailscale preview mappings from finished tasks.
3. **Safety boundary:** Never stop or delete a sandbox owned by another active chat, and never destroy a sandbox with unexported diffs/bundles (`--no-snapshots` erases the VM on stop). Include exact sandbox IDs, owners/branches, and export status in the approval plan.
