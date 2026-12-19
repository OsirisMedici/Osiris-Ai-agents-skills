#!/usr/bin/env python3
"""Verify active Osiris fork feature markers inside packaged Resources/app.asar
and confirm parked experiments remain absent.
"""

import json
import struct
import sys
from pathlib import Path

ACTIVE_MARKERS = [
    ("configured-browser", "server", "T3CODE_SERVER_BROWSER_EXECUTABLE"),
    ("browser-viewport-fit", "server", "sizeViewer"),
    ("screenshot-copy-image-single-row", "web", "Copy image"),
    ("universal-prompt-suggestions-fallback", "server", "prompt_suggestion"),
    ("usage-provider-drag-reorder", "web", "providerOrder"),
    ("skills-copilot", "web", "@container/composer-surface"),
    ("browser-speed-batch-webmcp", "server", "preview_batch"),
    ("long-thread-prompt-suggestions", "server", "earlier content truncated"),
    ("agent-cursor-codex-feel", "desktop", "mountAgentCursor"),
    ("skills-copilot-groups-and-editor", "desktop", "t3-skills"),
    ("usage-limits-pace-lock", "web", "t3code:limit-pace:v1"),
    ("speechify-read-aloud-and-prompt-accept", "web", "4.5"),
    ("isolated-background-browser-slots", "server", "reclaimIdleSlot"),
    ("voice-dictation-stall-and-read-aloud-footer", "web", "Microphone capture did not stop"),
]

PARKED_FORBIDDEN_MARKERS = [
    ("composer-workflow-planning-and-loops", "web", "WorkflowPlanner"),
    ("composer-workflow-planning-and-loops", "web", "ProjectLoops"),
    ("composer-workflow-planning-and-loops", "web", "ComposerWorkflow"),
]


def scan_asar(asar_path: Path, patches_json: Path | None = None):
    active_ids = None
    if patches_json and patches_json.exists():
        reg = json.loads(patches_json.read_text(encoding="utf-8"))
        active_ids = {p["id"] for p in reg.get("patches", [])}

    with asar_path.open("rb") as f:
        _, _, _, jlen = struct.unpack("<IIII", f.read(16))
        header = json.loads(f.read(jlen))
        data_start = 16 + ((jlen + 3) & ~3)

        def collect_text(node, prefix="", exts=(".mjs", ".cjs", ".js")):
            chunks = []
            for name, child in node.get("files", {}).items():
                rel = f"{prefix}/{name}" if prefix else name
                if "files" in child:
                    chunks.extend(collect_text(child, rel, exts))
                elif not child.get("unpacked") and "offset" in child and name.endswith(exts):
                    f.seek(data_start + int(child["offset"]))
                    chunks.append((rel, f.read(child["size"]).decode("utf-8", "ignore")))
            return chunks

        desktop_files = collect_text(
            header["files"]["apps"]["files"]["desktop"]["files"]["dist-electron"],
            "apps/desktop/dist-electron",
        )
        server_files = collect_text(
            header["files"]["apps"]["files"]["server"]["files"]["dist"],
            "apps/server/dist",
        )

    blobs = {
        "desktop": "\n".join(text for _, text in desktop_files),
        "server": "\n".join(
            text for rel, text in server_files if not rel.startswith("apps/server/dist/client/")
        ),
        "web": "\n".join(
            text for rel, text in server_files if rel.startswith("apps/server/dist/client/")
        ),
    }

    failed = []
    for patch_id, bucket, needle in ACTIVE_MARKERS:
        if active_ids is not None and patch_id not in active_ids:
            print(f"[SKIP] {patch_id} (retired/not in active patches.json)")
            continue
        ok = needle in blobs[bucket]
        print(f"[{'PASS' if ok else 'FAIL'}] {patch_id} ({bucket} marker={needle!r})")
        if not ok:
            failed.append(patch_id)

    for parked_id, bucket, forbidden in PARKED_FORBIDDEN_MARKERS:
        present = forbidden in blobs[bucket]
        print(
            f"[{'FAIL' if present else 'PASS'}] parked {parked_id} absent ({bucket} marker={forbidden!r})"
        )
        if present:
            failed.append(f"forbidden:{forbidden}")

    if failed:
        raise SystemExit(f"Marker verification failed: {failed}")
    print("ALL MARKERS VERIFIED!")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Usage: verify_asar_markers.py <app.asar> [patches.json]")
    patches = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1] / "references/patches.json"
    scan_asar(Path(sys.argv[1]), patches)
