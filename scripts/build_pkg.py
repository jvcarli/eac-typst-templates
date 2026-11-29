#!/usr/bin/env python3

"""
Builds a distributable copy of the package at <REPO_ROOT>/build/<pkg>/.
Respects .typstignore. The name and version are read from typst.toml.
"""

import fnmatch
import os
import shutil
from pathlib import Path
from get_pkg_env import REPO_ROOT, PKG_NAME


def load_ignores() -> list[tuple[bool, str]]:
    """Return list of (negated, pattern) tuples."""
    ignore_file = REPO_ROOT / ".typstignore"
    if not ignore_file.exists():
        return []
    result = []
    for line in ignore_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("!"):
            result.append((True, line[1:].rstrip("/")))
        else:
            result.append((False, line.rstrip("/")))
    return result


def is_ignored(rel: Path, ignores: list[tuple[bool, str]]) -> bool:
    """
    Apply ignore rules in order. Last matching rule wins.
    * matches across directory separators (unlike gitignore).
    .git and .typstignore are excluded automatically.
    """
    rel_str = rel.as_posix()
    if rel_str in (".git", ".typstignore"):
        return True
    ignored = False
    for negated, pattern in ignores:
        if fnmatch.fnmatch(rel_str, pattern) or fnmatch.fnmatch(
            rel_str, pattern + "/*"
        ):
            ignored = not negated
    return ignored


def collect_files(ignores: list[tuple[bool, str]]) -> list[Path]:
    """Collect all files under REPO_ROOT not matched by ignores."""
    files = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT, followlinks=False):
        dirpath = Path(dirpath)

        # Prune ignored directories before recursing into them
        pruned = []
        for d in dirnames:
            rel_dir = (dirpath / d).relative_to(REPO_ROOT)
            if is_ignored(rel_dir, ignores):
                continue  # skip this directory entirely
            pruned.append(d)
        dirnames[:] = pruned   # modify in-place for os.walk

        # Collect files
        for filename in filenames:
            f = dirpath / filename
            rel = f.relative_to(REPO_ROOT)
            if not is_ignored(rel, ignores):
                files.append(rel)
    return sorted(files)


def copy_package(target: Path) -> int:
    """
    Copy the package files (respecting .typstignore) into target,
    replacing any previous contents. Returns the number of files copied.
    """
    files = collect_files(load_ignores())

    if target.is_junction():
        os.rmdir(target)  # removes only the junction, not what it points to
        print("Replacing existing link.")
    elif target.is_symlink():
        target.unlink()
        print("Replacing existing link.")
    elif target.exists():
        shutil.rmtree(target)
        print("Overwriting existing copy.")

    for rel in files:
        dest = target / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / rel, dest)

    return len(files)


def main():
    target = REPO_ROOT / "build" / "package" / PKG_NAME

    print(f"Building {PKG_NAME}")
    print(f"  {REPO_ROOT}")
    print(f"  -> {target}")

    count = copy_package(target)

    print(f"Done. ({count} files)")


if __name__ == "__main__":
    main()
