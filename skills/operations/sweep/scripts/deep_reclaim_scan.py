#!/usr/bin/env python3
"""Read-only deep Mac disk reclaim scanner for Sweep.

Measures known safe-reclaimable caches, completed T3 desktop update staging,
T3 logs/artifacts, optional deep-clean targets, and dynamically flags any other
large (>150 MB) folders under ~/Library/Caches and ~/.local/state.

Never modifies files, touches browser logins/cookies/profiles, or inspects file contents.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import pathlib
import platform
import subprocess
import time

HOME = pathlib.Path.home()
DYNAMIC_THRESHOLD_BYTES = 150 * 1024 * 1024  # 150 MB

# Protected subpaths that must never appear as dynamic cache recommendations
PROTECTED_NAMES = {
    'CloudKit', 'com.apple.Safari', 'com.apple.HomeKit', 'com.apple.homed',
    'GeoServices', 'com.raycast.macos', 'io.tailscale.ipn.macsys',
    'osiris-git-backup', 'osiris-tooling', 'osiris-whatsapp', 'mac-rescue',
    'whisper', 'huggingface',
}


def du_bytes(path, timeout=30):
    p = pathlib.Path(path)
    if not p.exists() or p.is_symlink():
        return 0
    try:
        r = subprocess.run(['/usr/bin/du', '-sk', str(p)], capture_output=True, text=True, timeout=timeout)
        if r.returncode in (0, 1) and r.stdout.strip():
            first = r.stdout.strip().splitlines()[0].split('\t', 1)[0]
            if first.isdigit():
                return int(first) * 1024
    except (OSError, subprocess.TimeoutExpired):
        pass
    return 0


def measure_item(item):
    paths = item['paths']
    total = 0
    existing = []
    for raw in paths:
        p = pathlib.Path(raw)
        if not p.exists() or p.is_symlink():
            continue
        b = du_bytes(p)
        if b > 0:
            total += b
            existing.append({'path': str(p), 'bytes': b, 'gb': round(b / 1e9, 2)})
    return {
        'id': item['id'],
        'label': item['label'],
        'tier': item['tier'],  # 'safe' | 'optional'
        'reversible': item['reversible'],
        'note': item['note'],
        'total_bytes': total,
        'total_gb': round(total / 1e9, 2),
        'entries': existing,
    }


def collect_targets(active_antigravity_hash=None):
    targets = []

    # 1. Completed T3 desktop update staging folders (~/.local/state/t3-desktop-updates/*)
    t3_updates_dir = HOME / '.local' / 'state' / 't3-desktop-updates'
    if t3_updates_dir.is_dir():
        children = [str(c) for c in sorted(t3_updates_dir.iterdir()) if c.is_dir() and not c.is_symlink()]
        if children:
            targets.append({
                'id': 't3_desktop_updates',
                'label': 'Old T3 update build staging',
                'tier': 'safe',
                'reversible': 'Already installed or published on GitHub Releases',
                'note': 'Completed T3 desktop release staging folders; never touches /Applications/T3 Code (Nightly).app',
                'paths': children,
            })

    # 2. Browser & T3 HTTP/Code caches ONLY (never profiles, cookies, passwords, IndexedDB, LocalStorage)
    browser_cache_paths = [
        str(HOME / 'Library' / 'Caches' / 'Google' / 'Chrome'),
        str(HOME / 'Library' / 'Application Support' / 't3code-v2' / 'Cache'),
        str(HOME / 'Library' / 'Application Support' / 't3code-v2' / 'Code Cache'),
    ]
    partitions_dir = HOME / 'Library' / 'Application Support' / 't3code-v2' / 'Partitions'
    if partitions_dir.is_dir():
        for part in sorted(partitions_dir.iterdir()):
            if part.is_dir() and not part.is_symlink():
                for sub in ('Cache', 'Code Cache'):
                    cand = part / sub
                    if cand.is_dir():
                        browser_cache_paths.append(str(cand))
    targets.append({
        'id': 'browser_t3_caches',
        'label': 'Chrome + T3 HTTP/Code caches',
        'tier': 'safe',
        'reversible': 'Auto-rebuilds as pages load; zero logins, cookies, or profiles touched',
        'note': 'Cache subdirectories only; parent dirs preserved',
        'paths': browser_cache_paths,
    })

    # 3. Package & tool download caches (100% rebuildable; never ~/.colima VM disk)
    pkg_cache_paths = [
        str(HOME / '.bun' / 'install' / 'cache'),
        str(HOME / 'Library' / 'Caches' / 'colima'),
        str(HOME / '.npm'),
        str(HOME / 'Library' / 'Caches' / 'electron'),
        str(HOME / 'Library' / 'Caches' / 'Homebrew'),
        str(HOME / 'Library' / 'Caches' / 'so.eden.desktop'),
        str(HOME / 'Library' / 'Caches' / 'Codex'),
    ]
    targets.append({
        'id': 'package_tool_caches',
        'label': 'Package & tool download caches',
        'tier': 'safe',
        'reversible': '100% auto-rebuildable on next install/run',
        'note': 'Bun, Colima cache (not VM disk), npm, Electron, Homebrew, Eden, Codex caches',
        'paths': pkg_cache_paths,
    })

    # 4. Old T3 logs, scratch & research browser artifacts
    t3_log_paths = [
        str(HOME / '.t3' / 'userdata' / 'logs' / 'provider'),
        str(HOME / '.t3' / 'userdata' / 'browser-artifacts'),
        str(HOME / '.t3' / 'scratch'),
    ]
    logs_dir = HOME / '.t3' / 'userdata' / 'logs'
    if logs_dir.is_dir():
        for f in sorted(logs_dir.iterdir()):
            if f.is_file() and ('.trace.ndjson.' in f.name):
                t3_log_paths.append(str(f))
    targets.append({
        'id': 't3_logs_artifacts',
        'label': 'Old T3 logs, scratch & browser artifacts',
        'tier': 'safe',
        'reversible': 'Disposable rotated traces & finished research captures',
        'note': 'Never touches active server.trace.ndjson or statev2.sqlite',
        'paths': t3_log_paths,
    })

    # 5. Optional Deep Clean: Antigravity brain/ step screenshots per provider
    ag_root = HOME / '.t3' / 'userdata' / 'providers' / 'antigravity'
    if ag_root.is_dir():
        for prov in sorted(ag_root.iterdir()):
            if not prov.is_dir() or prov.is_symlink():
                continue
            if active_antigravity_hash and prov.name == active_antigravity_hash:
                continue
            brain_dir = prov / 'antigravity-acp' / 'brain'
            if brain_dir.is_dir():
                targets.append({
                    'id': f'antigravity_brain_{prov.name[:8]}',
                    'label': f'Optional: Antigravity brain media ({prov.name[:8]})',
                    'tier': 'optional',
                    'reversible': 'Cannot be undone; deletes past step screenshots/outputs while keeping conversations/',
                    'note': 'Verify this provider hash is not the active running session before approving',
                    'paths': [str(brain_dir)],
                })

    return targets


def scan_dynamic_hotspots(already_covered):
    covered = set(already_covered)
    hotspots = []
    for root in (HOME / 'Library' / 'Caches', HOME / '.local' / 'state', HOME / '.cache'):
        if not root.is_dir():
            continue
        children = [c for c in root.iterdir() if c.is_dir() and not c.is_symlink() and c.name not in PROTECTED_NAMES]
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(du_bytes, c, 15): c for c in children}
            for fut, c in futs.items():
                if str(c) in covered:
                    continue
                b = fut.result()
                if b >= DYNAMIC_THRESHOLD_BYTES:
                    hotspots.append({
                        'path': str(c),
                        'bytes': b,
                        'gb': round(b / 1e9, 2),
                        'parent': str(root),
                    })
    hotspots.sort(key=lambda x: x['bytes'], reverse=True)
    return hotspots[:15]


def write_report(path, report):
    p = pathlib.Path(path).expanduser()
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'w') as f:
        os.fchmod(f.fileno(), 0o600)
        json.dump(report, f, indent=2)
        f.write('\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', help='Private JSON receipt path (mode 0600)')
    parser.add_argument('--active-antigravity-hash',
                        help='Skip this Antigravity provider hash from optional brain cleanup')
    args = parser.parse_args()
    if platform.system() != 'Darwin':
        parser.error('This helper requires macOS.')

    started = time.monotonic()
    s = os.statvfs('/System/Volumes/Data')
    capacity = s.f_blocks * s.f_frsize
    available = s.f_bavail * s.f_frsize

    targets = collect_targets(args.active_antigravity_hash)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        buckets = list(ex.map(measure_item, targets))

    # Filter out tiny (<10 MB) buckets to keep output focused
    buckets = [b for b in buckets if b['total_bytes'] >= 10 * 1024 * 1024]
    buckets.sort(key=lambda b: (0 if b['tier'] == 'safe' else 1, -b['total_bytes']))

    covered_paths = {e['path'] for b in buckets for e in b['entries']}
    covered_paths.add(str(HOME / '.local' / 'state' / 't3-desktop-updates'))
    covered_paths.add(str(HOME / 'Library' / 'Caches' / 'Google'))
    hotspots = scan_dynamic_hotspots(covered_paths)

    safe_bytes = sum(b['total_bytes'] for b in buckets if b['tier'] == 'safe')
    opt_bytes = sum(b['total_bytes'] for b in buckets if b['tier'] == 'optional')

    report = {
        'read_only': True,
        'measured_at': datetime.datetime.now().astimezone().isoformat(),
        'elapsed_seconds': round(time.monotonic() - started, 2),
        'data_volume': {
            'capacity_bytes': capacity,
            'capacity_gib': round(capacity / (1024 ** 3), 2),
            'available_bytes': available,
            'available_gib': round(available / (1024 ** 3), 2),
            'available_gb': round(available / 1e9, 2),
        },
        'reclaim_summary': {
            'safe_bytes': safe_bytes,
            'safe_gb': round(safe_bytes / 1e9, 2),
            'optional_bytes': opt_bytes,
            'optional_gb': round(opt_bytes / 1e9, 2),
            'total_with_optional_gb': round((safe_bytes + opt_bytes) / 1e9, 2),
            'projected_after_safe_gib': round((available + safe_bytes) / (1024 ** 3), 1),
            'projected_after_deep_gib': round((available + safe_bytes + opt_bytes) / (1024 ** 3), 1),
        },
        'buckets': buckets,
        'other_large_hotspots': hotspots,
        'limits': [
            'Estimates reflect allocated folder sizes; actual APFS reclaimed bytes can vary with snapshots and clones.',
            'Always recheck active processes and exclude the active Antigravity provider hash before clearing brain/.',
        ],
    }

    if args.output:
        write_report(args.output, report)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
