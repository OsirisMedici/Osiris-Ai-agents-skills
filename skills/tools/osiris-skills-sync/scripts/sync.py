#!/usr/bin/env python3
"""Update local skills from GitHub, install curated packs across agents, and publish reviewed batches."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

REPO_URL = "https://github.com/OsirisMedici/Osiris-Ai-agents-skills.git"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
IGNORED_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
PRIVATE_DIRS = {"client-data", "evidence", "runs", "credentials"}
INVENTORY = Path("docs/skill-sync-inventory.json")
STATE_DIRECTORY = ".osiris-skills-sync"
AGENT_ORDER = ("claude", "codex", "cursor")
AGENT_LABELS = {
    "claude": "Claude Code",
    "codex": "Codex",
    "cursor": "Cursor",
}
CATALOG_LINK = """## Sync across computers

For the team pack (`team-best`) across Claude Code, Codex, and Cursor:

```sh
curl -fsSL https://raw.githubusercontent.com/OsirisMedici/Osiris-Ai-agents-skills/main/install.sh | bash
```

To sync the entire library into Codex, run:

```sh
git clone https://github.com/OsirisMedici/Osiris-Ai-agents-skills.git
cd Osiris-Ai-agents-skills
python3 skills/tools/osiris-skills-sync/scripts/sync.py --apply
```

On Windows, use `py -3` if Python is installed under that command. Reopen your
agent session to discover the new skills. For later updates, invoke
[`$osiris-skills-sync`](skills/tools/osiris-skills-sync/SKILL.md). Pulling
requires no GitHub account. Pass `--skills-dir` to target a custom folder or
`--agents claude,codex,cursor` to target specific tools.

The sync installs missing packages and updates tracked copies with no local
edits. It reports differing pre-existing copies and leaves those in place.
Each updated copy has a local backup. Run the script without flags to preview
the work. GitHub contributors can also publish reviewed packages with
`--apply --publish NAME` or `--apply --publish NAME:CATEGORY`.

The [sync inventory](docs/skill-sync-inventory.json) lists the current packages
and file hashes.
"""


def git(*args, cwd=None, capture=False):
    command = ["git"]
    if shutil.which("gh"):
        command += ["-c", "credential.https://github.com.helper=!gh auth git-credential"]
    return subprocess.run(
        command + list(args), cwd=cwd, check=True, text=True, capture_output=capture,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    ).stdout


def agent_root(agent):
    home = Path.home()
    if agent == "claude":
        return Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser()
    if agent == "codex":
        return Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    if agent == "cursor":
        return Path(os.environ.get("CURSOR_CONFIG_DIR") or home / ".cursor").expanduser()
    raise ValueError(f"Unsupported agent: {agent}")


def agent_skills_dir(agent):
    return agent_root(agent) / "skills"


def detect_installed_agents():
    detected = []
    for agent in AGENT_ORDER:
        root = agent_root(agent)
        if root.exists() or shutil.which(agent):
            detected.append(agent)
    return detected


def resolve_targets(agents_spec, skills_dir_arg):
    if agents_spec is None:
        default_dir = skills_dir_arg or agent_skills_dir("codex")
        return [(None, default_dir.expanduser().resolve())]
    spec = agents_spec.strip().lower()
    if spec == "all":
        selected = list(AGENT_ORDER)
    elif spec == "auto":
        selected = detect_installed_agents()
        if not selected:
            print("No existing Claude Code, Codex, or Cursor directories detected; targeting all three.")
            selected = list(AGENT_ORDER)
    else:
        selected = []
        for raw in spec.split(","):
            item = raw.strip()
            if not item:
                continue
            if item not in AGENT_LABELS:
                choices = ", ".join(AGENT_ORDER)
                raise ValueError(f"Unknown agent '{item}'. Choose from: {choices}, auto, all")
            if item not in selected:
                selected.append(item)
        if not selected:
            raise ValueError("--agents must name at least one agent, 'auto', or 'all'")
    return [(agent, agent_skills_dir(agent).resolve()) for agent in selected]


def package_files(root, *, publishing=False):
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"Expected a real skill directory at {root}")
    files = {}
    for directory, directories, names in os.walk(root):
        folder = Path(directory)
        directories[:] = sorted(name for name in directories if name not in IGNORED_DIRS)
        for name in directories + sorted(names):
            path = folder / name
            if path.is_symlink():
                raise ValueError(f"Symlink inside {root.name}: {path.relative_to(root)}")
            if publishing and (name in PRIVATE_DIRS or (
                name != ".env.example" and (name == ".env" or name.startswith(".env."))
            ) or path.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}):
                raise ValueError(f"Private file or directory in {root.name}: {path.relative_to(root)}")
            if name in names and name != ".DS_Store" and path.suffix != ".pyc":
                if not path.is_file():
                    raise ValueError(f"Unsupported file in {root.name}: {path.relative_to(root)}")
                files[path.relative_to(root)] = path
    return files


def fingerprint(files):
    return {
        path.as_posix(): {
            "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "executable": bool(source.stat().st_mode & 0o100),
        }
        for path, source in sorted(files.items())
    }


def validate_skill(name, files):
    entry = files.get(Path("SKILL.md"))
    if entry is None:
        raise ValueError(f"{name} is missing SKILL.md")
    lines = entry.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{name} is missing YAML frontmatter")
    frontmatter = lines[1:lines.index("---", 1)]
    if f"name: {name}" not in frontmatter:
        raise ValueError(f"{name} must match its frontmatter name")


def copy_files(files, destination):
    for relative, source in files.items():
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def remote_packages(checkout):
    packages = {}
    for entry in sorted((checkout / "skills").glob("*/*/SKILL.md")):
        if any(path.is_symlink() for path in (entry, entry.parent, entry.parent.parent, checkout / "skills")):
            raise ValueError(f"Symlink in remote package path: {entry.relative_to(checkout)}")
        name = entry.parent.name
        if name in packages or not NAME.fullmatch(name) or not NAME.fullmatch(entry.parent.parent.name):
            raise ValueError(f"Invalid or duplicate remote skill: {entry.relative_to(checkout)}")
        packages[name] = entry.parent
    return packages


def load_packs(checkout, packages):
    packs_dir = checkout / "packs"
    packs = {}
    if not packs_dir.exists():
        return packs
    if packs_dir.is_symlink() or not packs_dir.is_dir():
        raise ValueError(f"Expected a real directory at {packs_dir}")
    for entry in sorted(packs_dir.glob("*.json")):
        if entry.is_symlink():
            raise ValueError(f"Symlink pack manifest: {entry.relative_to(checkout)}")
        data = json.loads(entry.read_text(encoding="utf-8"))
        pack_name = data.get("name")
        if pack_name != entry.stem or not NAME.fullmatch(pack_name):
            raise ValueError(f"Pack name must match filename in {entry.relative_to(checkout)}")
        skills = data.get("skills")
        if not isinstance(skills, list) or not skills or len(skills) != len(set(skills)):
            raise ValueError(f"Pack {pack_name} must list unique skill names")
        missing = [skill for skill in skills if skill not in packages]
        if missing:
            raise ValueError(f"Pack {pack_name} references missing skill(s): {', '.join(missing)}")
        packs[pack_name] = data
    return packs


def read_state(state_dir):
    manifest = state_dir / "installed.json"
    return json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}


def read_config(state_dir):
    config = state_dir / "config.json"
    return json.loads(config.read_text(encoding="utf-8")) if config.exists() else {}


def write_json_atomic(path, payload, state_dir):
    with tempfile.TemporaryDirectory(prefix="manifest-", dir=state_dir) as directory:
        staged = Path(directory) / path.name
        staged.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        staged.replace(path)


def select_packages(packages, packs, state_dir, explicit_pack, all_skills):
    if all_skills:
        return None, packages
    pack_name = explicit_pack
    if pack_name is None:
        configured = read_config(state_dir).get("pack")
        if configured:
            if configured not in packs:
                raise ValueError(f"Configured pack '{configured}' no longer exists; pass --pack NAME or --all-skills")
            print(f"Using configured pack: {configured} (pass --all-skills to sync the full library)")
            pack_name = configured
    if pack_name is None:
        return None, packages
    if pack_name not in packs:
        available = ", ".join(sorted(packs)) or "none"
        raise ValueError(f"Unknown pack '{pack_name}'. Available packs: {available}")
    selected_names = packs[pack_name]["skills"]
    return pack_name, {name: packages[name] for name in selected_names}


def report(checkout, packages, skills_dir, state, *, show_candidates=True):
    plan = []
    up_to_date = 0
    variants = 0
    for name, published in packages.items():
        local = skills_dir / name
        published_hash = fingerprint(package_files(published))
        if not os.path.lexists(local):
            print(f"  Missing: {name}")
            plan.append((name, None, published_hash))
            continue
        try:
            local_hash = fingerprint(package_files(local))
        except ValueError:
            local_hash = None
        if local_hash == published_hash:
            state[name] = published_hash
            up_to_date += 1
        elif local_hash is not None and local_hash == state.get(name):
            print(f"  Update: {name}")
            plan.append((name, local_hash, published_hash))
        else:
            print(f"  Variant (kept local): {local} <> {published.relative_to(checkout)}")
            variants += 1
    if show_candidates and skills_dir.exists():
        candidates = sorted({
            entry.parent.name for entry in skills_dir.glob("*/SKILL.md")
            if NAME.fullmatch(entry.parent.name)
        } - packages.keys())
        print("  Local-only candidates:", ", ".join(candidates) or "none")
    return plan, up_to_date, variants


def publish(checkout, packages, source_dir, selections):
    changes = []
    for selection in selections:
        name, separator, category = selection.partition(":")
        if not NAME.fullmatch(name) or (separator and not NAME.fullmatch(category)):
            raise ValueError(f"Expected NAME or NAME:CATEGORY, got {selection}")
        previous = packages.get(name)
        if previous and separator and previous.parent.name != category:
            raise ValueError(f"{name} already belongs in {previous.parent.name}")
        if previous is None and not separator:
            raise ValueError(f"Choose a category for {name} with --publish {name}:CATEGORY")
        destination = previous or checkout / "skills" / category / name
        if destination.parent.is_symlink() or (previous is None and os.path.lexists(destination)):
            raise ValueError(f"Unexpected existing publication path for {name}")
        files = package_files(source_dir / name, publishing=True)
        validate_skill(name, files)
        before = fingerprint(package_files(previous)) if previous else {}
        after = fingerprint(files)
        if before.keys() - after.keys():
            raise ValueError(f"{name} would remove published files. Review that change in Git.")
        if before != after:
            changes.append((destination, files))
        packages[name] = destination

    if not changes:
        print("Selected packages already match GitHub.")
        return

    with tempfile.TemporaryDirectory(prefix="osiris-skills-scan-") as directory:
        scan = Path(directory)
        for destination, files in changes:
            copy_files(files, scan / destination.name)
        subprocess.run(["gitleaks", "dir", "--redact=100", "--no-banner", str(scan)], check=True)
        for destination, files in changes:
            copy_files(package_files(scan / destination.name), destination)

    inventory = {
        name: {"path": folder.relative_to(checkout).as_posix(), "files": fingerprint(package_files(folder))}
        for name, folder in sorted(packages.items())
    }
    (checkout / INVENTORY).parent.mkdir(exist_ok=True)
    (checkout / INVENTORY).write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    readme = checkout / "README.md"
    contents = readme.read_text(encoding="utf-8") if readme.exists() else ""
    if INVENTORY.as_posix() not in contents:
        readme.write_text(contents.rstrip() + "\n\n" + CATALOG_LINK, encoding="utf-8")
    paths = [destination.relative_to(checkout).as_posix() for destination, _ in changes]
    git("add", "--", *paths, INVENTORY.as_posix(), "README.md", cwd=checkout)
    for destination, _ in changes:
        tracked = git(
            "ls-files", "-z", "--", destination.relative_to(checkout).as_posix(),
            cwd=checkout, capture=True,
        ).strip("\0").split("\0")
        expected = {(destination / path).relative_to(checkout).as_posix() for path in package_files(destination)}
        if set(tracked) != expected:
            raise ValueError(f"Git did not stage the complete {destination.name} package")
    git("diff", "--cached", "--check", cwd=checkout)
    git("commit", "-m", "Sync reviewed skills: " + ", ".join(path.name for path, _ in changes), cwd=checkout)
    git("push", "origin", "HEAD:refs/heads/main", cwd=checkout)
    print("Published:", git("rev-parse", "HEAD", cwd=checkout, capture=True).strip())


def install(name, published, skills_dir, state_dir, local_hash, published_hash):
    files = package_files(published)
    validate_skill(name, files)
    destination = skills_dir / name
    backup = None
    with tempfile.TemporaryDirectory(prefix="install-", dir=state_dir) as directory:
        staged = Path(directory) / name
        copy_files(files, staged)
        if fingerprint(package_files(staged)) != published_hash:
            raise ValueError(f"Staged files did not match GitHub for {name}")
        if local_hash is not None:
            if not destination.is_dir() or fingerprint(package_files(destination)) != local_hash:
                print(f"  Skipped {name}: local files changed during sync")
                return False
            backups = state_dir / "backups"
            backups.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=backups)) / name
            destination.rename(backup)
        try:
            if os.path.lexists(destination):
                raise FileExistsError(f"A local entry appeared at {destination}")
            staged.rename(destination)
        except OSError:
            if backup and not os.path.lexists(destination):
                backup.rename(destination)
            raise
    if backup:
        print(f"  Updated: {name} (backup: {backup})")
    else:
        print(f"  Installed: {name}")
    return True


def sync_local(checkout, packages, skills_dir, state_dir, *, pack_name=None, clear_pack=False):
    state = read_state(state_dir)
    plan, up_to_date, variants = report(
        checkout, packages, skills_dir, state, show_candidates=(pack_name is None),
    )
    installed = updated = 0
    for name, local_hash, published_hash in plan:
        if install(name, packages[name], skills_dir, state_dir, local_hash, published_hash):
            state[name] = published_hash
            installed += local_hash is None
            updated += local_hash is not None
    write_json_atomic(state_dir / "installed.json", state, state_dir)
    if pack_name is not None or clear_pack:
        config = read_config(state_dir)
        if clear_pack:
            config.pop("pack", None)
        else:
            config["pack"] = pack_name
        write_json_atomic(state_dir / "config.json", config, state_dir)
    print(
        f"  Summary: installed {installed}, updated {updated}, "
        f"up to date {up_to_date}, variants kept {variants} (total in selection: {len(packages)})."
    )


def checkout_repo(repo_dir_arg, temp_dir):
    if repo_dir_arg is not None:
        checkout = repo_dir_arg.expanduser().resolve()
        if not (checkout / "skills").is_dir():
            raise ValueError(f"--repo-dir does not contain a skills directory: {checkout}")
        rev = "local"
        if (checkout / ".git").exists():
            rev = git("rev-parse", "HEAD", cwd=checkout, capture=True).strip()
        return checkout, rev
    checkout = Path(temp_dir)
    git("clone", "--quiet", "--depth", "1", "--branch", "main", REPO_URL, temp_dir)
    rev = git("rev-parse", "HEAD", cwd=checkout, capture=True).strip()
    return checkout, rev


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, help="Target a single custom skills directory")
    parser.add_argument(
        "--agents",
        help="Target agent skill folders: comma-separated list of claude,codex,cursor, or 'auto', or 'all'",
    )
    parser.add_argument("--pack", help="Install or update a curated pack from packs/<NAME>.json (e.g. team-best)")
    parser.add_argument("--all-skills", action="store_true", help="Sync the full library and clear any pinned pack")
    parser.add_argument("--list-packs", action="store_true", help="List available curated packs and exit")
    parser.add_argument("--repo-dir", type=Path, help="Use an existing local clone instead of cloning from GitHub")
    parser.add_argument("--source-dir", type=Path, help="Directory containing reviewed package folders")
    parser.add_argument("--apply", action="store_true", help="Install or update local packages and push selected changes")
    parser.add_argument("--publish", action="append", default=[], metavar="NAME[:CATEGORY]")
    args = parser.parse_args()

    if args.skills_dir and args.agents:
        parser.error("Use either --skills-dir or --agents, not both")
    if args.pack and args.all_skills:
        parser.error("Use either --pack or --all-skills, not both")
    names = [item.split(":")[0] for item in args.publish]
    if args.publish and (not args.apply or len(names) != len(set(names))):
        parser.error("--publish requires --apply and each package can be selected only once")
    if args.publish and (args.agents or args.pack or args.repo_dir):
        parser.error("--publish targets a single --skills-dir against the live GitHub repository")

    targets = resolve_targets(args.agents, args.skills_dir)

    with tempfile.TemporaryDirectory(prefix="osiris-skills-sync-") as directory:
        checkout, rev = checkout_repo(args.repo_dir, directory)
        packages = remote_packages(checkout)
        packs = load_packs(checkout, packages)

        if args.list_packs:
            if not packs:
                print("No packs defined in this repository.")
                return
            for name, data in sorted(packs.items()):
                print(f"{name} ({len(data['skills'])} skills): {data.get('description', '')}")
            return

        print("Repository revision:", rev)

        if args.publish:
            _, primary_dir = targets[0]
            source_dir = (args.source_dir or primary_dir).expanduser().resolve()
            state_dir = primary_dir / STATE_DIRECTORY
            if state_dir.is_symlink():
                raise ValueError(f"Expected a real state directory at {state_dir}")
            state_dir.mkdir(parents=True, exist_ok=True)
            lock = state_dir / "lock"
            try:
                lock.mkdir()
            except FileExistsError:
                raise ValueError(f"Another sync holds {lock}. If it stopped, verify it exited before removing the lock.")
            try:
                publish(checkout, packages, source_dir, args.publish)
                rev = git("rev-parse", "HEAD", cwd=checkout, capture=True).strip()
                print("Repository revision:", rev)
                sync_local(checkout, packages, primary_dir, state_dir)
            finally:
                lock.rmdir()
            return

        for agent, skills_dir in targets:
            label = f"{AGENT_LABELS[agent]} ({skills_dir})" if agent else str(skills_dir)
            print(f"\nTarget: {label}")
            state_dir = skills_dir / STATE_DIRECTORY
            if state_dir.is_symlink():
                raise ValueError(f"Expected a real state directory at {state_dir}")
            active_pack, selected = select_packages(packages, packs, state_dir, args.pack, args.all_skills)
            scope = f"pack '{active_pack}'" if active_pack else "full library"
            print(f"Scope: {scope} ({len(selected)} skills)")
            if not args.apply:
                report(checkout, selected, skills_dir, read_state(state_dir), show_candidates=(active_pack is None))
                continue
            state_dir.mkdir(parents=True, exist_ok=True)
            lock = state_dir / "lock"
            try:
                lock.mkdir()
            except FileExistsError:
                raise ValueError(f"Another sync holds {lock}. If it stopped, verify it exited before removing the lock.")
            try:
                sync_local(
                    checkout, selected, skills_dir, state_dir,
                    pack_name=active_pack if args.pack else None,
                    clear_pack=args.all_skills,
                )
            finally:
                lock.rmdir()

        if args.apply:
            print("\nDone. Start a new session in your AI tool so it loads the installed skills.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Sync stopped: {error}", file=sys.stderr)
        sys.exit(1)
