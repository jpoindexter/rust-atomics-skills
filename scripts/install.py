#!/usr/bin/env python3
"""Manage user-level directory links to this checkout."""
import argparse
import os
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "skills"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", type=Path, default=Path(os.environ.get("CODEX_HOME", "~/.codex"))/"skills")
parser.add_argument("--router-only", action="store_true")
actions = parser.add_mutually_exclusive_group()
actions.add_argument("--check", action="store_true")
actions.add_argument("--remove", action="store_true")
args = parser.parse_args()
dest = args.root.expanduser().resolve()
entries = [f.parent for f in sorted(source.glob("*/SKILL.md"))
           if not args.router_only or f.parent.name == "rust-atomics"]
if source / "rust-atomics" not in entries or source == dest or source in dest.parents:
    parser.error("Use an intact checkout and an independent installation directory.")
linked, missing, conflicts = [], [], []
for path in entries:
    link = dest / path.name
    if link.is_symlink() and link.resolve() == path:
        linked.append(link)
    elif link.exists() or link.is_symlink():
        conflicts.append(link)
    else:
        missing.append((link, path))

if args.remove:
    for link in linked:
        if link.is_symlink() and link.resolve() == source / link.name:
            link.unlink()
    print(f"Removed {len(linked)} matching links")
elif conflicts:
    parser.error(f"Occupied name {conflicts[0]}. No links changed.")
elif args.check and missing:
    parser.error(f"{len(missing)} missing, including {missing[0][0]}")
else:
    if missing:
        dest.mkdir(parents=True, exist_ok=True)
        for link, path in missing:
            link.symlink_to(path, target_is_directory=True)
    print(f"Found {len(entries)} linked skills under {dest}")
