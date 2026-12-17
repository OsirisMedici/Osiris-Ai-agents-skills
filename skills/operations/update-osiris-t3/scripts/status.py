#!/usr/bin/env python3
"""Read-only inventory for the Osiris T3 update skill; never build or install."""

import argparse
import json
import plistlib
import platform
import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse


def command(args, cwd=None):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed (exit {result.returncode})")
    return result.stdout.strip()


def fork_matches(remote, fork):
    if remote.startswith("git@github.com:"):
        return remote.split(":", 1)[1].removesuffix(".git").lower() == fork.lower()
    parsed = urlparse(remote)
    return parsed.hostname == "github.com" and parsed.path.strip("/").removesuffix(".git").lower() == fork.lower()


def git_succeeds(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, check=False
    ).returncode == 0


def source_status(repo, registry):
    if not repo.is_dir() or not git_succeeds(repo, "rev-parse", "--is-inside-work-tree"):
        return {"path": str(repo), "available": False, "next": "Locate the fork checkout or prepare one in an authorized location, then rerun with --repo."}
    remote = command(["git", "remote", "get-url", "origin"], cwd=repo)
    return {
        "path": str(repo),
        "available": True,
        "origin_matches_fork": fork_matches(remote, registry["fork"]),
        "head": command(["git", "rev-parse", "HEAD"], cwd=repo),
        "branch": command(["git", "branch", "--show-current"], cwd=repo),
        "clean": not command(["git", "status", "--porcelain"], cwd=repo),
        "patches": [
            {
                "id": patch["id"],
                "commit": patch["commit"],
                "available_locally": git_succeeds(repo, "cat-file", "-e", patch["commit"] + "^{commit}"),
                "ancestor_of_source_head": git_succeeds(repo, "merge-base", "--is-ancestor", patch["commit"], "HEAD"),
            }
            for patch in registry["patches"]
        ],
    }


def desktop_status():
    if platform.system() != "Darwin":
        return {"verified": False, "next": "Run on the MacBook to inspect /Applications/T3 Code (Nightly).app."}
    app = Path("/Applications/T3 Code (Nightly).app")
    if not app.is_dir():
        return {"verified": False, "app": str(app), "installed": False}
    info_plist = app / "Contents/Info.plist"
    update_yml = app / "Contents/Resources/app-update.yml"
    report = {"verified": True, "app": str(app), "installed": True}
    if info_plist.exists():
        with info_plist.open("rb") as fh:
            plist = plistlib.load(fh)
        report["version"] = plist.get("CFBundleShortVersionString")
        report["bundle_id"] = plist.get("CFBundleIdentifier")
    if update_yml.exists():
        feed = {}
        for line in update_yml.read_text().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                feed[k.strip()] = v.strip()
        report["update_feed"] = {
            "owner": feed.get("owner"),
            "repo": feed.get("repo"),
            "channel": feed.get("channel"),
            "releaseType": feed.get("releaseType"),
        }
    return report


def server_status(t3_home):
    report = {"home": str(t3_home), "running_pid": None, "server_version": None}
    runtime_file = t3_home / "userdata/server-runtime.json"
    if runtime_file.exists():
        runtime = json.loads(runtime_file.read_text())
        report["running_pid"] = runtime.get("pid")
        report["server_version"] = runtime.get("serverVersion")
        report["origin"] = runtime.get("origin")
        report["started_at"] = runtime.get("startedAt")
    return report


def choose_release(releases, channel):
    pattern = re.compile(r"^v?\d+\.\d+\.\d+" + (r"-nightly\.\d{8}\.\d+$" if channel == "nightly" else r"$"))
    candidates = [
        release for release in releases
        if not release.get("draft") and pattern.fullmatch(release.get("tag_name", ""))
        and (channel != "stable" or not release.get("prerelease"))
        and release.get("published_at")
    ]
    if not candidates:
        return None
    release = max(candidates, key=lambda value: value["published_at"])
    return {"tag": release["tag_name"], "published_at": release["published_at"], "url": release["html_url"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--home-dir", type=Path, default=Path.home() / ".t3")
    parser.add_argument("--channel", choices=["nightly", "stable"])
    parser.add_argument("--check-upstream", action="store_true", help="Read published releases via gh; does not fetch, build, publish, or install.")
    args = parser.parse_args()
    registry = json.loads((Path(__file__).resolve().parents[1] / "references/patches.json").read_text())
    repo = (args.repo or Path(registry["source_checkout"])).expanduser().resolve()
    report = {
        "mode": "read-only inventory; no build or installation performed",
        "host": {"system": platform.system(), "architecture": platform.machine()},
        "fork": registry["fork"],
        "release_branch": registry.get("release_branch", registry.get("suggested_release_branch")),
        "source": source_status(repo, registry),
        "server": server_status(args.home_dir.expanduser().resolve()),
        "desktop": desktop_status(),
    }
    if args.check_upstream:
        channel = args.channel or registry["default_channel"]
        upstream_releases = json.loads(command(["gh", "api", f"repos/{registry['upstream']}/releases?per_page=100"]))
        chosen_upstream = choose_release(upstream_releases, channel)
        if not chosen_upstream:
            raise RuntimeError(f"No published {channel} release in the first 100 upstream releases; resolve it explicitly.")
        report["upstream_release"] = {"channel": channel, **chosen_upstream}
        fork_releases = json.loads(command(["gh", "api", f"repos/{registry['fork']}/releases?per_page=30"]))
        chosen_fork = choose_release(fork_releases, channel)
        report["fork_release"] = {"channel": channel, **chosen_fork} if chosen_fork else None
        branch = report["release_branch"]
        if branch:
            try:
                ref = json.loads(command(["gh", "api", f"repos/{registry['fork']}/git/ref/heads/{branch}"]))
                report["fork_release_branch_sha"] = ref.get("object", {}).get("sha")
            except RuntimeError:
                report["fork_release_branch_sha"] = None
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        raise SystemExit(f"Preflight incomplete: {error}")
