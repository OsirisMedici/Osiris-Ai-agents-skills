#!/usr/bin/env python3
"""Repack T3 Code macOS arm64 app.asar with freshly built desktop, server, and web bundles.

Preserves all upstream native addons, unpacked node_modules entries, and entitlements
bit-for-bit, updates package.json version/commit, unpacks Office/font/3D client assets
matching upstream macOfficeUnpackPatterns, recomputes ElectronAsarIntegrity in Info.plist,
and points Contents/Resources/app-update.yml to OsirisMedici/t3code (nightly prerelease).
"""

import hashlib
import json
import os
import plistlib
import shutil
import struct
import sys
from pathlib import Path

BLOCK_SIZE = 4 * 1024 * 1024
UNPACK_ASSET_EXTS = {".zst", ".wasm", ".ttf", ".woff2", ".glb"}


def file_integrity(data: bytes) -> dict:
    blocks = (
        [
            hashlib.sha256(data[i : i + BLOCK_SIZE]).hexdigest()
            for i in range(0, max(1, len(data)), BLOCK_SIZE)
        ]
        if data
        else [hashlib.sha256(b"").hexdigest()]
    )
    return {
        "algorithm": "SHA256",
        "hash": hashlib.sha256(data).hexdigest(),
        "blockSize": BLOCK_SIZE,
        "blocks": blocks,
    }


def main():
    if len(sys.argv) != 6:
        raise SystemExit(
            "Usage: repack_asar.py <app_path> <dist_electron_dir> <server_dist_dir> <version> <short_sha>"
        )
    app_path = Path(sys.argv[1])
    dist_electron_dir = Path(sys.argv[2])
    server_dist_dir = Path(sys.argv[3])
    version = sys.argv[4]
    short_sha = sys.argv[5]

    resources = app_path / "Contents" / "Resources"
    asar_path = resources / "app.asar"
    unpacked_root = resources / "app.asar.unpacked"

    with asar_path.open("rb") as f:
        header_pickle = f.read(16)
        _, _, _, orig_json_len = struct.unpack("<IIII", header_pickle)
        orig_header_bytes = f.read(orig_json_len)
        padded_len = (orig_json_len + 3) & ~3
        orig_data_start = 16 + padded_len
        orig_header = json.loads(orig_header_bytes)

        pkg_meta = orig_header["files"]["package.json"]
        f.seek(orig_data_start + int(pkg_meta["offset"]))
        pkg_json = json.loads(f.read(pkg_meta["size"]).decode("utf-8"))

        old_unpacked_server = unpacked_root / "apps" / "server" / "dist"
        if old_unpacked_server.exists():
            shutil.rmtree(old_unpacked_server)

        tmp_payload = resources / ".app.asar.payload.tmp"
        offset = 0

        with tmp_payload.open("wb") as out_payload:

            def append_bytes(data: bytes, executable: bool = False) -> dict:
                nonlocal offset
                entry = {
                    "size": len(data),
                    "offset": str(offset),
                    "integrity": file_integrity(data),
                }
                if executable:
                    entry["executable"] = True
                out_payload.write(data)
                offset += len(data)
                return entry

            def copy_orig_node(node: dict, rel: str) -> dict:
                nonlocal offset
                if "files" in node:
                    new_files = {}
                    for name, child in node["files"].items():
                        child_rel = f"{rel}/{name}" if rel else name
                        if child_rel == "package.json":
                            pkg_json["version"] = version
                            pkg_json["buildVersion"] = version
                            pkg_json["t3codeCommitHash"] = short_sha
                            raw = (json.dumps(pkg_json, indent=2) + "\n").encode("utf-8")
                            new_files[name] = append_bytes(raw)
                        elif child_rel == "apps/desktop/dist-electron":
                            new_files[name] = build_dir_node(
                                dist_electron_dir, child_rel, skip_maps=True
                            )
                        elif child_rel == "apps/server/dist":
                            new_files[name] = build_dir_node(
                                server_dist_dir, child_rel, skip_maps=True
                            )
                        else:
                            new_files[name] = copy_orig_node(child, child_rel)
                    out = {"files": new_files}
                    if node.get("unpacked"):
                        out["unpacked"] = True
                    return out
                if node.get("unpacked") or "link" in node:
                    return dict(node)
                f.seek(orig_data_start + int(node["offset"]))
                data = f.read(node["size"])
                entry = {
                    "size": node["size"],
                    "offset": str(offset),
                }
                if "integrity" in node:
                    entry["integrity"] = node["integrity"]
                else:
                    entry["integrity"] = file_integrity(data)
                if node.get("executable"):
                    entry["executable"] = True
                out_payload.write(data)
                offset += len(data)
                return entry

            def build_dir_node(src_dir: Path, rel_prefix: str, skip_maps: bool = True) -> dict:
                files = {}
                for item in sorted(src_dir.iterdir(), key=lambda p: p.name):
                    if skip_maps and item.name.endswith(".map"):
                        continue
                    item_rel = f"{rel_prefix}/{item.name}"
                    if item.is_symlink():
                        files[item.name] = {"link": os.readlink(item)}
                    elif item.is_dir():
                        files[item.name] = build_dir_node(item, item_rel, skip_maps=skip_maps)
                    else:
                        data = item.read_bytes()
                        is_exec = bool(item.stat().st_mode & 0o111)
                        should_unpack = (
                            item_rel.startswith("apps/server/dist/client/assets/")
                            and item.suffix.lower() in UNPACK_ASSET_EXTS
                        )
                        if should_unpack:
                            dest = unpacked_root / item_rel
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            dest.write_bytes(data)
                            entry = {
                                "size": len(data),
                                "unpacked": True,
                                "integrity": file_integrity(data),
                            }
                            if is_exec:
                                entry["executable"] = True
                            files[item.name] = entry
                        else:
                            files[item.name] = append_bytes(data, executable=is_exec)
                return {"files": files}

            new_header = copy_orig_node(orig_header, "")

    new_header_bytes = json.dumps(
        new_header, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    new_json_len = len(new_header_bytes)
    pad = (-new_json_len) & 3
    padded_header = new_header_bytes + (b"\x00" * pad)
    header_object_size = 4 + len(padded_header)
    header_size = 4 + header_object_size

    tmp_asar = resources / ".app.asar.new.tmp"
    with tmp_asar.open("wb") as out:
        out.write(struct.pack("<IIII", 4, header_size, header_object_size, new_json_len))
        out.write(padded_header)
        with tmp_payload.open("rb") as pl:
            shutil.copyfileobj(pl, out, length=8 * 1024 * 1024)

    tmp_payload.unlink()
    tmp_asar.replace(asar_path)

    integrity_hash = hashlib.sha256(new_header_bytes).hexdigest()
    asar_sha256 = hashlib.sha256()
    with asar_path.open("rb") as f:
        while chunk := f.read(4 * 1024 * 1024):
            asar_sha256.update(chunk)

    plist_path = app_path / "Contents" / "Info.plist"
    with plist_path.open("rb") as f:
        pl_data = plistlib.load(f)
    pl_data["CFBundleShortVersionString"] = version
    pl_data["CFBundleVersion"] = version
    pl_data.setdefault("ElectronAsarIntegrity", {})["Resources/app.asar"] = {
        "algorithm": "SHA256",
        "hash": integrity_hash,
    }
    with plist_path.open("wb") as f:
        plistlib.dump(pl_data, f, fmt=plistlib.FMT_XML)

    update_yml = resources / "app-update.yml"
    update_yml.write_text(
        "owner: OsirisMedici\n"
        "repo: t3code\n"
        "provider: github\n"
        "releaseType: prerelease\n"
        "channel: nightly\n"
        "updaterCacheDirName: t3code-updater\n",
        encoding="utf-8",
    )

    print(
        json.dumps(
            {
                "version": version,
                "short_sha": short_sha,
                "asar_bytes": asar_path.stat().st_size,
                "asar_sha256": asar_sha256.hexdigest(),
                "electron_asar_integrity_sha256": integrity_hash,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
