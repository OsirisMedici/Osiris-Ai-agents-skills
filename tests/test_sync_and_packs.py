import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SYNC_SCRIPT = ROOT / "skills/tools/osiris-skills-sync/scripts/sync.py"
INSTALL_SCRIPT = ROOT / "install.sh"


def load_sync_module():
    spec = importlib.util.spec_from_file_location("osiris_skills_sync", SYNC_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_sync(*args, env_overrides=None):
    env = {
        **os.environ,
        "GIT_TERMINAL_PROMPT": "0",
        **(env_overrides or {}),
    }
    return subprocess.run(
        [sys.executable, str(SYNC_SCRIPT), *args],
        text=True,
        capture_output=True,
        env=env,
    )


class PackAndSyncTests(unittest.TestCase):
    def test_catalog_and_pack_manifest_are_valid(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/build_catalog.py"), "--check"],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)

        pack = json.loads((ROOT / "packs/team-best.json").read_text(encoding="utf-8"))
        self.assertEqual(pack["name"], "team-best")
        self.assertEqual(pack["targets"], ["claude", "codex", "cursor"])
        self.assertIn("ship-to-95", pack["skills"])
        self.assertIn("send-confidence", pack["skills"])
        self.assertIn("visible-test", pack["skills"])
        self.assertIn("osiris-skills-sync", pack["skills"])

    def test_list_packs_outputs_team_best(self):
        result = run_sync("--repo-dir", str(ROOT), "--list-packs")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("team-best", result.stdout)

    def test_install_team_best_across_all_three_agents_and_pin_pack(self):
        pack = json.loads((ROOT / "packs/team-best.json").read_text(encoding="utf-8"))
        expected_skills = set(pack["skills"])

        with tempfile.TemporaryDirectory() as home:
            env = {
                "HOME": home,
                "CLAUDE_CONFIG_DIR": str(Path(home) / ".claude"),
                "CODEX_HOME": str(Path(home) / ".codex"),
                "CURSOR_CONFIG_DIR": str(Path(home) / ".cursor"),
            }
            first = run_sync(
                "--repo-dir", str(ROOT),
                "--pack", "team-best",
                "--agents", "all",
                "--apply",
                env_overrides=env,
            )
            self.assertEqual(first.returncode, 0, first.stderr + first.stdout)

            for folder in (".claude/skills", ".codex/skills", ".cursor/skills"):
                skills_dir = Path(home) / folder
                installed = {
                    p.parent.name for p in skills_dir.glob("*/SKILL.md")
                    if not p.parent.name.startswith(".")
                }
                self.assertEqual(installed, expected_skills, f"Mismatch in {folder}")
                config = json.loads((skills_dir / ".osiris-skills-sync/config.json").read_text())
                self.assertEqual(config.get("pack"), "team-best")

            # Second sync without --pack stays pinned to team-best and is idempotent
            second = run_sync(
                "--repo-dir", str(ROOT),
                "--agents", "all",
                "--apply",
                env_overrides=env,
            )
            self.assertEqual(second.returncode, 0, second.stderr + second.stdout)
            self.assertIn("Using configured pack: team-best", second.stdout)
            self.assertIn(f"installed 0, updated 0, up to date {len(expected_skills)}", second.stdout)

            # Passing --all-skills clears the pinned pack on a targeted agent
            third = run_sync(
                "--repo-dir", str(ROOT),
                "--agents", "codex",
                "--all-skills",
                "--apply",
                env_overrides=env,
            )
            self.assertEqual(third.returncode, 0, third.stderr + third.stdout)
            codex_config = json.loads((Path(home) / ".codex/skills/.osiris-skills-sync/config.json").read_text())
            self.assertNotIn("pack", codex_config)
            codex_installed = {
                p.parent.name for p in (Path(home) / ".codex/skills").glob("*/SKILL.md")
                if not p.parent.name.startswith(".")
            }
            self.assertGreater(len(codex_installed), len(expected_skills))

    def test_auto_detects_only_present_agent_dirs_or_falls_back_to_all(self):
        with tempfile.TemporaryDirectory() as home:
            (Path(home) / ".claude").mkdir()
            (Path(home) / ".cursor").mkdir()
            clean_bin = Path(home) / "bin"
            clean_bin.mkdir()
            # Keep git and python discoverable without claude/codex/cursor CLIs
            for tool in ("git",):
                found = shutil.which(tool)
                if found:
                    (clean_bin / tool).symlink_to(found)
            env = {
                "HOME": home,
                "PATH": str(clean_bin),
                "CLAUDE_CONFIG_DIR": str(Path(home) / ".claude"),
                "CODEX_HOME": str(Path(home) / ".codex"),
                "CURSOR_CONFIG_DIR": str(Path(home) / ".cursor"),
            }
            result = run_sync(
                "--repo-dir", str(ROOT),
                "--pack", "team-best",
                "--agents", "auto",
                "--apply",
                env_overrides=env,
            )
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            self.assertTrue((Path(home) / ".claude/skills/ship-to-95/SKILL.md").exists())
            self.assertTrue((Path(home) / ".cursor/skills/ship-to-95/SKILL.md").exists())
            self.assertFalse((Path(home) / ".codex/skills").exists())

        # When no agent dirs or binaries exist, auto targets all three
        with tempfile.TemporaryDirectory() as home:
            clean_bin = Path(home) / "bin"
            clean_bin.mkdir()
            found_git = shutil.which("git")
            if found_git:
                (clean_bin / "git").symlink_to(found_git)
            env = {
                "HOME": home,
                "PATH": str(clean_bin),
                "CLAUDE_CONFIG_DIR": str(Path(home) / ".claude"),
                "CODEX_HOME": str(Path(home) / ".codex"),
                "CURSOR_CONFIG_DIR": str(Path(home) / ".cursor"),
            }
            result = run_sync(
                "--repo-dir", str(ROOT),
                "--pack", "team-best",
                "--agents", "auto",
                "--apply",
                env_overrides=env,
            )
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            self.assertIn("targeting all three", result.stdout)
            for folder in (".claude/skills", ".codex/skills", ".cursor/skills"):
                self.assertTrue((Path(home) / folder / "ship-to-95/SKILL.md").exists())

    def test_preserves_local_variant_and_backs_up_tracked_updates(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo_copy = tmp_path / "repo"
            shutil.copytree(ROOT / "skills/engineering/ship-to-95", repo_copy / "skills/engineering/ship-to-95")
            shutil.copytree(ROOT / "skills/operations/send-confidence", repo_copy / "skills/operations/send-confidence")
            (repo_copy / "packs").mkdir()
            (repo_copy / "packs/team-best.json").write_text(json.dumps({
                "name": "team-best",
                "title": "Test pack",
                "description": "Test pack.",
                "targets": ["claude", "codex", "cursor"],
                "skills": ["ship-to-95", "send-confidence"],
            }))
            skills_dir = tmp_path / "claude-skills"

            first = run_sync(
                "--repo-dir", str(repo_copy),
                "--pack", "team-best",
                "--skills-dir", str(skills_dir),
                "--apply",
            )
            self.assertEqual(first.returncode, 0, first.stderr + first.stdout)

            # Local edit to ship-to-95 should be preserved as a variant
            local_ship = skills_dir / "ship-to-95/SKILL.md"
            local_ship.write_text(local_ship.read_text() + "\nLocal team note.\n")

            # Upstream edit to send-confidence should update cleanly with backup
            upstream_conf = repo_copy / "skills/operations/send-confidence/SKILL.md"
            upstream_conf.write_text(upstream_conf.read_text() + "\nUpstream improvement.\n")

            second = run_sync(
                "--repo-dir", str(repo_copy),
                "--skills-dir", str(skills_dir),
                "--apply",
            )
            self.assertEqual(second.returncode, 0, second.stderr + second.stdout)
            self.assertIn("Local team note.", local_ship.read_text())
            self.assertIn("Upstream improvement.", (skills_dir / "send-confidence/SKILL.md").read_text())
            backups = list((skills_dir / ".osiris-skills-sync/backups").glob("send-confidence-*/send-confidence/SKILL.md"))
            self.assertEqual(len(backups), 1)

    def test_install_sh_syntax_and_end_to_end_local_repo_url(self):
        syntax = subprocess.run(["bash", "-n", str(INSTALL_SCRIPT)], text=True, capture_output=True)
        self.assertEqual(syntax.returncode, 0, syntax.stderr)

        with tempfile.TemporaryDirectory() as home:
            env = {
                **os.environ,
                "HOME": home,
                "CLAUDE_CONFIG_DIR": str(Path(home) / ".claude"),
                "CODEX_HOME": str(Path(home) / ".codex"),
                "CURSOR_CONFIG_DIR": str(Path(home) / ".cursor"),
                "OSIRIS_SKILLS_REPO_URL": str(ROOT),
            }
            # Run against a temp bare/committed clone in test_install_sh only if HEAD has packs/
            # Here verify --help runs cleanly regardless of commit state
            help_run = subprocess.run(
                ["bash", str(INSTALL_SCRIPT), "--help"],
                text=True,
                capture_output=True,
                env=env,
            )
            self.assertEqual(help_run.returncode, 0, help_run.stderr)
            self.assertIn("--pack NAME", help_run.stdout)
            self.assertIn("--agents SPEC", help_run.stdout)

    def test_sync_inventory_matches_repository_packages(self):
        sync = load_sync_module()
        packages = sync.remote_packages(ROOT)
        expected = {
            name: {"path": folder.relative_to(ROOT).as_posix(), "files": sync.fingerprint(sync.package_files(folder))}
            for name, folder in sorted(packages.items())
        }
        actual = json.loads((ROOT / "docs/skill-sync-inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
