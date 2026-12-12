#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${OSIRIS_SKILLS_REPO_URL:-https://github.com/OsirisMedici/Osiris-Ai-agents-skills.git}"
PACK="team-best"
AGENTS="auto"
APPLY=1
ALL_SKILLS=0
LIST_PACKS=0
EXTRA_ARGS=()

usage() {
  cat <<'EOF'
Install Osiris's curated AI agent skills for Claude Code, Codex, and Cursor.

Usage:
  install.sh [options]

Options:
  --pack NAME      Curated pack to install (default: team-best)
  --all-skills     Install the full library instead of a curated pack
  --agents SPEC    Target agents: auto, all, or comma-separated claude,codex,cursor (default: auto)
  --skills-dir DIR Install into a single custom skills directory
  --list-packs     List available packs and exit
  --dry-run        Preview changes without modifying files
  -h, --help       Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --pack)
      [[ $# -ge 2 ]] || { echo "Missing value for --pack" >&2; exit 2; }
      PACK="$2"
      ALL_SKILLS=0
      shift 2
      ;;
    --all-skills)
      ALL_SKILLS=1
      shift
      ;;
    --agents)
      [[ $# -ge 2 ]] || { echo "Missing value for --agents" >&2; exit 2; }
      AGENTS="$2"
      shift 2
      ;;
    --skills-dir)
      [[ $# -ge 2 ]] || { echo "Missing value for --skills-dir" >&2; exit 2; }
      AGENTS=""
      EXTRA_ARGS+=("--skills-dir" "$2")
      shift 2
      ;;
    --list-packs)
      LIST_PACKS=1
      shift
      ;;
    --dry-run)
      APPLY=0
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if ! command -v git >/dev/null 2>&1; then
  echo "Git is required. Install Git and re-run." >&2
  exit 1
fi

PYTHON_BIN=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1; then
    if "$candidate" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 9) else 1)' >/dev/null 2>&1; then
      PYTHON_BIN="$candidate"
      break
    fi
  fi
done

if [[ -z "$PYTHON_BIN" ]]; then
  echo "Python 3.9 or later is required. Install Python 3 and re-run." >&2
  exit 1
fi

TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/osiris-skills-install.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

git clone --quiet --depth 1 --branch main "$REPO_URL" "$TMP_DIR/repo"

CMD=("$PYTHON_BIN" "$TMP_DIR/repo/skills/tools/osiris-skills-sync/scripts/sync.py" "--repo-dir" "$TMP_DIR/repo")

if [[ "$LIST_PACKS" -eq 1 ]]; then
  CMD+=("--list-packs")
else
  if [[ "$ALL_SKILLS" -eq 1 ]]; then
    CMD+=("--all-skills")
  elif [[ -n "$PACK" ]]; then
    CMD+=("--pack" "$PACK")
  fi
  if [[ -n "$AGENTS" ]]; then
    CMD+=("--agents" "$AGENTS")
  fi
  if [[ "$APPLY" -eq 1 ]]; then
    CMD+=("--apply")
  fi
  if [[ "${#EXTRA_ARGS[@]}" -gt 0 ]]; then
    CMD+=("${EXTRA_ARGS[@]}")
  fi
fi

"${CMD[@]}"
