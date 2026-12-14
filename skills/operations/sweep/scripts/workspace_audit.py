#!/usr/bin/env python3
"""Read-only audit of Mac memory hygiene, local Git repos/worktrees, skills, PRs, and updates.

Never modifies repos, files, packages, or running processes. Never logs process
command-line arguments or file contents.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import time

HOME = pathlib.Path.home()
DEFAULT_PROJECT_ROOTS = [HOME / 'Desktop' / 'projects']
DEFAULT_DESKTOP_ROOT = HOME / 'Desktop'
DEFAULT_WORKTREE_ROOT = HOME / '.t3' / 'worktrees'
SENSITIVE_NAME_PATTERNS = (
    re.compile(r'(^|/)\.env(\.|$)', re.I),
    re.compile(r'\.(pem|key|p12|pfx|agekey|keystore|jks)$', re.I),
    re.compile(r'(^|/)(credentials|secrets|id_rsa|id_ed25519)(\.|$)', re.I),
)
PROCESS_GROUPS = {
    'vm_containers': ('colima', 'limactl', 'qemu', 'docker', 'vz'),
    'js_ts_runtimes': ('node', 'bun', 'deno', 'esbuild', 'vite', 'next-server'),
    'browsers': ('Google Chrome', 'Chromium', 'playwright', 'WebKit', 'Safari'),
    'editors_agents': ('T3 Code', 'Electron', 'codex', 'claude', 'antigravity', 'agy', 'Cursor'),
    'compilers_langs': ('cargo', 'rustc', 'rust-analyzer', 'python', 'python3', 'uv'),
}


def run_cmd(*args, cwd=None, timeout=15):
    try:
        r = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return {
            'exit_code': r.returncode,
            'stdout': r.stdout.rstrip('\r\n') if '--porcelain=v1' in args else r.stdout.strip(),
            'stderr': r.stderr.strip()[:1000],
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {'exit_code': None, 'error': str(exc)}


def redact_url(url):
    if not url:
        return ''
    return re.sub(r'(https?://)[^/@\s]+@', r'\1***@', url)


def write_report(path, report):
    p = pathlib.Path(path).expanduser()
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'w') as f:
        os.fchmod(f.fileno(), 0o600)
        json.dump(report, f, indent=2)
        f.write('\n')


PRESSURE_LABELS = {'1': 'normal', '2': 'warn', '4': 'critical'}


def audit_memory_hygiene():
    result = {}
    if platform.system() == 'Darwin':
        result['swap'] = run_cmd('/usr/sbin/sysctl', '-n', 'vm.swapusage').get('stdout', '')
        raw_pressure = run_cmd(
            '/usr/sbin/sysctl', '-n', 'kern.memorystatus_vm_pressure_level'
        ).get('stdout', '')
        result['pressure_level_raw'] = raw_pressure
        result['pressure_level'] = PRESSURE_LABELS.get(raw_pressure, 'unknown')
        mem_bytes_raw = run_cmd('/usr/sbin/sysctl', '-n', 'hw.memsize').get('stdout', '')
        if mem_bytes_raw.isdigit():
            result['total_ram_GB'] = round(int(mem_bytes_raw) / (1024 ** 3), 2)

    # Process RSS grouping using comm (never full args, to avoid leaking secrets)
    ps = run_cmd('/bin/ps', '-axo', 'pid=,rss=,pcpu=,comm=', timeout=10)
    group_totals = {k: {'rss_MB': 0.0, 'count': 0} for k in PROCESS_GROUPS}
    app_totals = {}
    top_procs = []
    if ps.get('exit_code') == 0:
        for line in ps['stdout'].splitlines():
            parts = line.strip().split(None, 3)
            if len(parts) < 4:
                continue
            pid_s, rss_s, cpu_s, comm = parts
            if not (pid_s.isdigit() and rss_s.isdigit()):
                continue
            rss_mb = round(int(rss_s) / 1024.0, 1)
            base = os.path.basename(comm)
            top_procs.append({'pid': int(pid_s), 'name': base, 'rss_MB': rss_mb, 'cpu_pct': cpu_s})
            app_match = re.search(r'/([^/]+\.app)/', comm)
            app_key = app_match.group(1) if app_match else base
            if app_key not in app_totals:
                app_totals[app_key] = {'app': app_key, 'rss_MB': 0.0, 'count': 0}
            app_totals[app_key]['rss_MB'] = round(app_totals[app_key]['rss_MB'] + rss_mb, 1)
            app_totals[app_key]['count'] += 1
            lower = base.lower()
            for group, tokens in PROCESS_GROUPS.items():
                if any(tok.lower() in lower for tok in tokens):
                    group_totals[group]['rss_MB'] = round(group_totals[group]['rss_MB'] + rss_mb, 1)
                    group_totals[group]['count'] += 1
                    break
        top_procs.sort(key=lambda x: x['rss_MB'], reverse=True)
    result['process_groups'] = group_totals
    result['app_rss_top'] = sorted(app_totals.values(), key=lambda x: x['rss_MB'], reverse=True)[:12]
    result['top_memory_processes'] = top_procs[:15]
    result['auto_reclaimable_ram_MB'] = round(group_totals['vm_containers']['rss_MB'], 1)

    # Colima / Docker local VM check (read-only)
    if shutil.which('colima'):
        colima_res = run_cmd('colima', 'list', '--json', timeout=10)
        result['colima'] = colima_res if colima_res.get('exit_code') == 0 else {'status': 'unavailable_or_stopped'}

    # Agent memories & global rules freshness
    mem_dir = HOME / '.codex' / 'memories'
    if mem_dir.exists():
        total_bytes = 0
        file_count = 0
        key_files = {}
        for name in ('MEMORY.md', 'memory_summary.md', 'raw_memories.md'):
            fp = mem_dir / name
            if fp.is_file():
                st = fp.stat()
                key_files[name] = {
                    'size_KB': round(st.st_size / 1024.0, 1),
                    'modified_at': datetime.datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),
                }
        for root, _, files in os.walk(mem_dir):
            if '.git' in root.split(os.sep):
                continue
            for fn in files:
                fp = pathlib.Path(root) / fn
                try:
                    total_bytes += fp.stat().st_size
                    file_count += 1
                except OSError:
                    continue
        result['agent_memories'] = {
            'path': str(mem_dir),
            'total_MB': round(total_bytes / (1024 ** 2), 2),
            'file_count': file_count,
            'key_files': key_files,
        }
    else:
        result['agent_memories'] = {'path': str(mem_dir), 'exists': False}

    rules_files = {}
    for label, p in (
        ('rules_dir', HOME / '.config' / 'osiris-agent-rules'),
        ('codex_agents_md', HOME / '.codex' / 'AGENTS.md'),
        ('claude_md', HOME / '.claude' / 'CLAUDE.md'),
        ('gemini_md', HOME / '.gemini' / 'GEMINI.md'),
    ):
        if p.exists():
            st = p.stat()
            entry = {
                'path': str(p),
                'exists': True,
                'modified_at': datetime.datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),
            }
            if p.is_dir():
                entry['rule_count'] = sum(1 for f in p.glob('*.md'))
            rules_files[label] = entry
        else:
            rules_files[label] = {'path': str(p), 'exists': False}
    result['agent_rules'] = rules_files
    return result


def discover_git_checkouts(extra_roots):
    candidates = []
    seen = set()

    def add_if_git(path, kind):
        try:
            real = path.resolve()
        except OSError:
            return
        if str(real) in seen:
            return
        if (path / '.git').exists():
            seen.add(str(real))
            candidates.append((path, kind))

    for root in DEFAULT_PROJECT_ROOTS:
        if root.is_dir():
            for child in sorted(root.iterdir()):
                if child.is_dir() and not child.name.startswith('.'):
                    add_if_git(child, 'project')

    # Catch top-level duplicate clones sitting directly on ~/Desktop/*
    if DEFAULT_DESKTOP_ROOT.is_dir():
        for child in sorted(DEFAULT_DESKTOP_ROOT.iterdir()):
            if child.is_dir() and not child.name.startswith('.') and child.name != 'projects':
                add_if_git(child, 'desktop_clone')

    if DEFAULT_WORKTREE_ROOT.is_dir():
        for repo_dir in sorted(DEFAULT_WORKTREE_ROOT.iterdir()):
            if not repo_dir.is_dir() or repo_dir.name.startswith('.'):
                continue
            if (repo_dir / '.git').exists():
                add_if_git(repo_dir, 'worktree')
            else:
                for wt in sorted(repo_dir.iterdir()):
                    if wt.is_dir() and not wt.name.startswith('.'):
                        add_if_git(wt, 'worktree')

    for raw in extra_roots:
        p = pathlib.Path(raw).expanduser()
        if p.is_dir():
            if (p / '.git').exists():
                add_if_git(p, 'extra')
            else:
                for child in sorted(p.iterdir()):
                    if child.is_dir():
                        add_if_git(child, 'extra')

    return candidates


def audit_single_repo(path, kind, today_iso):
    info = {'path': str(path), 'name': path.name, 'kind': kind}
    remote = run_cmd('git', '-C', str(path), 'remote', 'get-url', 'origin')
    info['origin'] = redact_url(remote.get('stdout', '')) if remote.get('exit_code') == 0 else ''

    branch = run_cmd('git', '-C', str(path), 'symbolic-ref', '--short', 'HEAD')
    detached = branch.get('exit_code') != 0
    info['branch'] = branch.get('stdout', '') if not detached else 'HEAD (detached)'
    info['detached'] = detached

    head = run_cmd('git', '-C', str(path), 'rev-parse', '--short', 'HEAD')
    info['head_sha'] = head.get('stdout', '') if head.get('exit_code') == 0 else ''

    head_date = run_cmd('git', '-C', str(path), 'log', '-1', '--format=%cI')
    info['head_date'] = head_date.get('stdout', '') if head_date.get('exit_code') == 0 else ''

    upstream = run_cmd('git', '-C', str(path), 'rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}')
    has_upstream = upstream.get('exit_code') == 0
    info['upstream'] = upstream.get('stdout', '') if has_upstream else None

    ahead, behind = 0, 0
    if has_upstream:
        counts = run_cmd('git', '-C', str(path), 'rev-list', '--left-right', '--count', 'HEAD...@{u}')
        if counts.get('exit_code') == 0:
            parts = counts['stdout'].split()
            if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                ahead, behind = int(parts[0]), int(parts[1])
    info['ahead'] = ahead
    info['behind'] = behind

    # Catch commits on local/worktree branches that have no upstream tracking ref
    unpushed_not_on_origin = 0
    if info['head_sha']:
        unpushed_res = run_cmd('git', '-C', str(path), 'rev-list', '--count', 'HEAD', '--not', '--remotes=origin')
        if unpushed_res.get('exit_code') == 0 and unpushed_res['stdout'].isdigit():
            unpushed_not_on_origin = int(unpushed_res['stdout'])
    info['unpushed_commits_not_on_origin'] = unpushed_not_on_origin

    status = run_cmd('git', '-C', str(path), 'status', '--porcelain=v1', '-uall')
    # A broken submodule can hide edits in the parent checkout. A partial
    # inventory can show work at risk, but can never establish a clean tree.
    info['status_verified'] = status.get('exit_code') == 0
    if not info['status_verified']:
        status = run_cmd('git', '-C', str(path), 'status', '--porcelain=v1', '-uall', '--ignore-submodules=all')
    staged = unstaged = untracked = 0
    potential_secrets = []
    if status.get('exit_code') == 0 and status['stdout']:
        for line in status['stdout'].splitlines():
            if len(line) < 3:
                continue
            x, y = line[0], line[1]
            fname = line[3:].split(' -> ')[-1].strip('"')
            if x == '?' and y == '?':
                untracked += 1
            else:
                if x != ' ':
                    staged += 1
                if y != ' ':
                    unstaged += 1
            if any(pat.search(fname) for pat in SENSITIVE_NAME_PATTERNS):
                potential_secrets.append(fname)
    info['staged_count'] = staged
    info['unstaged_count'] = unstaged
    info['untracked_count'] = untracked
    info['dirty'] = (staged + unstaged + untracked) > 0
    if potential_secrets:
        info['potential_secret_files'] = potential_secrets[:20]

    stash = run_cmd('git', '-C', str(path), 'stash', 'list')
    stash_lines = [l for l in stash.get('stdout', '').splitlines() if l.strip()] if stash.get('exit_code') == 0 else []
    info['stash_count'] = len(stash_lines)

    # Extra safety audit for clean worktrees & duplicate Desktop clones so pruning is 1-pass
    if kind in ('worktree', 'desktop_clone') and info['status_verified'] and not info['dirty'] and info['stash_count'] == 0:
        ign = run_cmd('git', '-C', str(path), 'status', '--ignored', '--porcelain=v1')
        ignored_count = sum(1 for l in (ign.get('stdout') or '').splitlines() if l.startswith('!! ')) if ign.get('exit_code') == 0 else -1
        nested_count = 0
        for root_dir, dirnames, filenames in os.walk(path):
            if root_dir == str(path):
                dirnames[:] = [d for d in dirnames if d not in ('.git', 'node_modules', '.next', 'dist', 'target')]
                continue
            if '.git' in dirnames or '.git' in filenames:
                nested_count += 1
                dirnames[:] = []
                continue
            dirnames[:] = [d for d in dirnames if d not in ('node_modules', '.next', 'dist', 'target')]
        on_origin = False
        if info['head_sha']:
            rem = run_cmd('git', '-C', str(path), 'branch', '-r', '--contains', 'HEAD')
            if rem.get('exit_code') == 0:
                on_origin = any(l.strip().startswith('origin/') for l in rem['stdout'].splitlines())
        du_res = run_cmd('/usr/bin/du', '-sk', str(path), timeout=15)
        alloc_bytes = 0
        if du_res.get('exit_code') == 0 and du_res['stdout']:
            first = du_res['stdout'].splitlines()[0].split('\t', 1)[0]
            if first.isdigit():
                alloc_bytes = int(first) * 1024
        info['ignored_count'] = ignored_count
        info['nested_git_count'] = nested_count
        info['on_origin'] = on_origin
        info['allocated_bytes'] = alloc_bytes
        info['safe_prune_candidate'] = bool(
            ignored_count == 0
            and nested_count == 0
            and on_origin
            and ahead == 0
            and unpushed_not_on_origin == 0
        )
    else:
        info['safe_prune_candidate'] = False

    today_log = run_cmd(
        'git', '-C', str(path), 'log', f'--since={today_iso} 00:00:00', '--format=%h %s', '-n', '10'
    )
    commits_today = [l for l in today_log.get('stdout', '').splitlines() if l.strip()] if today_log.get('exit_code') == 0 else []
    info['commits_today'] = commits_today

    flags = []
    if not info['status_verified']:
        flags.append('status_unverified')
        if not info['dirty']:
            info['dirty'] = None
    if info['dirty']:
        flags.append('dirty')
    if ahead > 0 or unpushed_not_on_origin > 0:
        flags.append('unpushed')
    if behind > 0:
        flags.append('behind')
    if not has_upstream and info['head_sha']:
        flags.append('no_upstream')
    if detached:
        flags.append('detached')
    if info['stash_count'] > 0:
        flags.append('has_stash')
    if potential_secrets:
        flags.append('potential_secret_files')
    info['flags'] = flags
    return info


def audit_skills_health():
    canonical = HOME / '.codex' / 'skills'
    mirrors = {
        'agents': HOME / '.agents' / 'skills',
        'claude': HOME / '.claude' / 'skills',
    }
    report = {'canonical_dir': str(canonical), 'mirrors': {}}
    canonical_skills = set()
    if canonical.is_dir():
        for item in canonical.iterdir():
            if item.name.startswith('.'):
                continue
            if item.is_dir() or item.is_symlink():
                canonical_skills.add(item.name)
    report['canonical_count'] = len(canonical_skills)

    for label, mdir in mirrors.items():
        if not mdir.exists():
            report['mirrors'][label] = {'path': str(mdir), 'exists': False}
            continue
        broken = []
        non_symlink_dupes = []
        present = set()
        for item in mdir.iterdir():
            if item.name.startswith('.'):
                continue
            present.add(item.name)
            if item.is_symlink():
                if not item.exists():
                    broken.append(item.name)
            elif item.name in canonical_skills:
                non_symlink_dupes.append(item.name)
        missing_from_mirror = sorted(canonical_skills - present)
        report['mirrors'][label] = {
            'path': str(mdir),
            'count': len(present),
            'broken_symlinks': sorted(broken),
            'non_symlink_duplicates': sorted(non_symlink_dupes),
            'missing_from_canonical_count': len(missing_from_mirror),
            'missing_from_canonical_sample': missing_from_mirror[:15],
        }
    return report


def audit_machine_updates(check_updates):
    versions = {}
    for tool, args in (
        ('git', ['git', '--version']),
        ('bun', ['bun', '--version']),
        ('gh', ['gh', '--version']),
        ('boat', ['boat', '--version']),
        ('brew', ['brew', '--version']),
        ('tailscale', ['tailscale', 'version']),
        ('python3', ['python3', '--version']),
        ('rustc', ['rustc', '--version']),
    ):
        if shutil.which(tool):
            res = run_cmd(*args, timeout=8)
            first_line = (res.get('stdout') or '').splitlines()[:1]
            versions[tool] = first_line[0] if first_line else 'unknown'
        else:
            versions[tool] = None

    report = {'installed_versions': versions, 'network_checks_run': bool(check_updates)}
    if not check_updates:
        return report

    # Run network & T3 fork update checks in parallel to save 20-40s
    def check_brew():
        if not shutil.which('brew'):
            return None
        brew_res = run_cmd('brew', 'outdated', '--json=v2', timeout=25)
        if brew_res.get('exit_code') == 0:
            try:
                parsed = json.loads(brew_res['stdout'])
                formulae = [f.get('name') for f in parsed.get('formulae', [])]
                casks = [c.get('name') for c in parsed.get('casks', [])]
                return {
                    'formulae_count': len(formulae),
                    'formulae': formulae[:30],
                    'casks_count': len(casks),
                    'casks': casks[:30],
                }
            except json.JSONDecodeError:
                return {'error': 'failed to parse brew outdated JSON'}
        return {'error': brew_res.get('stderr') or brew_res.get('error')}

    def check_skills():
        sync_script = HOME / '.codex' / 'skills' / 'osiris-skills-sync' / 'scripts' / 'sync.py'
        if not sync_script.is_file():
            return None
        sync_res = run_cmd('python3', str(sync_script), timeout=30)
        lines = [l.strip() for l in (sync_res.get('stdout') or '').splitlines() if l.strip()]
        counts = {'update': 0, 'install': 0, 'missing': 0, 'variant': 0, 'local': 0}
        rev = None
        for line in lines:
            if line.startswith('Repository revision:'):
                rev = line.split(':', 1)[1].strip()
            for key in counts:
                if line.lower().startswith(key + ':'):
                    counts[key] += 1
        return {
            'new_installs_on_apply': [line.split(':', 1)[1].strip() for line in lines if line.lower().startswith(('missing:', 'install:'))],
            'updates_on_apply': [line.split(':', 1)[1].strip() for line in lines if line.lower().startswith('update:')],
            'exit_code': sync_res.get('exit_code'),
            'repo_revision': rev,
            'counts': counts,
            'sample_lines': lines[:20],
        }

    def check_prs():
        if not shutil.which('gh'):
            return None
        pr_res = run_cmd(
            'gh', 'search', 'prs', '--author', '@me', '--owner', 'OsirisMedici', '--state', 'open',
            '--sort', 'updated', '--limit', '20',
            '--json', 'repository,number,title,url,updatedAt,isDraft',
            timeout=20,
        )
        if pr_res.get('exit_code') == 0:
            try:
                return json.loads(pr_res['stdout'])
            except json.JSONDecodeError:
                return {'error': 'failed to parse gh pr JSON'}
        return {'error': pr_res.get('stderr') or pr_res.get('error')}

    def check_t3_fork():
        info = {}
        if platform.system() == 'Darwin':
            loc = run_cmd('/usr/bin/defaults', 'read', '/Applications/T3 Code (Nightly).app/Contents/Info', 'CFBundleShortVersionString', timeout=5)
            if loc.get('exit_code') == 0:
                info['installed_nightly'] = loc['stdout']
        if shutil.which('gh'):
            up = run_cmd('gh', 'release', 'list', '-R', 'pingdotgg/t3code', '-L', '1', '--json', 'tagName,publishedAt', timeout=15)
            if up.get('exit_code') == 0:
                try:
                    arr = json.loads(up['stdout'])
                    if arr:
                        info['upstream_latest'] = arr[0]
                except json.JSONDecodeError:
                    pass
        return info or None

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        f_brew = ex.submit(check_brew)
        f_skills = ex.submit(check_skills)
        f_prs = ex.submit(check_prs)
        f_t3 = ex.submit(check_t3_fork)
        if f_brew.result() is not None:
            report['brew_outdated'] = f_brew.result()
        if f_skills.result() is not None:
            report['skills_sync_dry_run'] = f_skills.result()
        if f_prs.result() is not None:
            report['open_github_prs'] = f_prs.result()
        if f_t3.result() is not None:
            report['t3_fork_status'] = f_t3.result()

    # macOS pending updates from local SoftwareUpdate preference cache (fast, non-blocking)
    if platform.system() == 'Darwin':
        su = run_cmd('/usr/bin/defaults', 'read', '/Library/Preferences/com.apple.SoftwareUpdate', 'RecommendedUpdates', timeout=5)
        if su.get('exit_code') == 0:
            report['macos_recommended_updates'] = {'status': 'ok', 'raw': su['stdout'][:1000]}
        else:
            report['macos_recommended_updates'] = {'status': 'none_cached_or_unavailable', 'detail': (su.get('stderr') or '')[:300]}

    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', help='Private JSON receipt path (mode 0600)')
    parser.add_argument('--extra-root', action='append', default=[],
                        help='Additional directory or git repo to inspect')
    parser.add_argument('--check-updates', action='store_true',
                        help='Also run read-only brew outdated, skills sync dry-run, open PRs, and cached macOS update checks')
    args = parser.parse_args()

    started = time.monotonic()
    today_iso = datetime.date.today().isoformat()
    discovered = discover_git_checkouts(args.extra_root)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        repos = list(ex.map(lambda pk: audit_single_repo(pk[0], pk[1], today_iso), discovered))
    needs_attention = [r for r in repos if r['flags']]
    safe_prunes = [r for r in repos if r.get('safe_prune_candidate')]

    report = {
        'read_only': True,
        'measured_at': datetime.datetime.now().astimezone().isoformat(),
        'memory_hygiene': audit_memory_hygiene(),
        'git_summary': {
            'total_checkouts': len(repos),
            'needs_attention_count': len(needs_attention),
            'status_unverified_count': sum(1 for r in repos if not r['status_verified']),
            'dirty_count': sum(1 for r in repos if r['dirty']),
            'unpushed_count': sum(1 for r in repos if 'unpushed' in r['flags']),
            'behind_count': sum(1 for r in repos if r['behind'] > 0),
            'no_upstream_count': sum(1 for r in repos if 'no_upstream' in r['flags']),
            'worktree_count': sum(1 for r in repos if r['kind'] == 'worktree'),
            'safe_prune_count': len(safe_prunes),
            'safe_prune_gb': round(sum(r.get('allocated_bytes', 0) for r in safe_prunes) / 1e9, 2),
        },
        'git_repos': repos,
        'skills_health': audit_skills_health(),
        'machine_updates': audit_machine_updates(args.check_updates),
        'elapsed_seconds': round(time.monotonic() - started, 2),
        'limits': [
            'Keep every status_unverified checkout. A failed status may hide edits, even with zero reported changes.',
            'Ahead/behind counts reflect local tracking refs unless git fetch was run separately.',
            'Process RSS uses comm names only; full command arguments are never inspected.',
            'Potential secret file matches are filename heuristics; always inspect exact diffs before staging.',
        ],
    }

    if args.output:
        write_report(args.output, report)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
