#!/usr/bin/env python3
"""Install only the reviewed text-only DC4I overlay. No network or third-party code."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def run(home, targets, action, root_override=None):
    if root_override is not None and len(targets) != 1:
        raise ValueError('root override requires exactly one target')
    if root_override is not None and (not root_override.is_absolute() or root_override.resolve() != root_override):
        raise ValueError('root override must be an absolute canonical path')
    rows = []
    for target in targets:
        root = root_override if root_override is not None else home / MANIFEST["targets"][target]
        for item in MANIFEST["skills"]:
            name = item["name"]
            source = ROOT / "skills" / name / "SKILL.md"
            data = source.read_bytes()
            if digest(data) != item["sha256"]:
                raise ValueError(f"source hash mismatch: {name}")
            folder = root / name
            dest = folder / "SKILL.md"
            # Never follow target symlinks or replace modified/user-owned files.
            # Existing regular root directories are required for an apply.
            if any(p.is_symlink() for p in (root, root.parent, folder, dest)):
                state = "CONFLICT"
            elif folder.exists():
                if folder.is_dir() and dest.is_file() and set(p.name for p in folder.iterdir()) == {"SKILL.md"} and digest(dest.read_bytes()) == item["sha256"]:
                    state = "MATCH"
                else:
                    state = "CONFLICT"
            else:
                state = "ABSENT"
            if action == "apply" and state == "ABSENT":
                if not root.is_dir():
                    state = "ROOT_MISSING"
                else:
                    try:
                        folder.mkdir()
                        with dest.open("xb") as file:
                            file.write(data)
                        state = "INSTALLED" if digest(dest.read_bytes()) == item["sha256"] else "HASH_MISMATCH"
                    except FileExistsError:
                        state = "CONFLICT"
            elif action == "rollback" and state == "MATCH":
                dest.unlink()
                folder.rmdir()
                state = "REMOVED"
            rows.append({"target": target, "name": name, "state": state, "sha256": item["sha256"]})
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["plan", "apply", "status", "rollback"], default="plan", nargs="?")
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--target", choices=list(MANIFEST["targets"]), action="append")
    parser.add_argument("--root", type=Path, help="Explicit canonical skill root for one target; use for intentionally relocated state")
    args = parser.parse_args()
    targets = list(dict.fromkeys(args.target or MANIFEST["targets"]))
    rows = run(args.home, targets, args.action, args.root)
    print(json.dumps({"action": args.action, "rows": rows}, indent=2))
    if any(row["state"] in {"CONFLICT", "ROOT_MISSING", "HASH_MISMATCH"} for row in rows):
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
