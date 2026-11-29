"""
Shared constants for dev scripts (REPO_ROOT, PKG_NAME, VERSION, PKG_DEV_DIR,
LOCAL_NAMESPACE) and helpers.
"""

import os
import sys
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

_pkg = tomllib.loads((REPO_ROOT / "typst.toml").read_text(encoding="utf-8"))["package"]

PKG_NAME = _pkg["name"]
VERSION = _pkg["version"]
PKG_DEV_DIR = REPO_ROOT / ".typst" / "cache" / "preview" / PKG_NAME / VERSION

# Namespace used for locally installed packages: #import "@local/<name>:<version>"
LOCAL_NAMESPACE = "local"


def local_packages_dir() -> Path:
    """
    Directory where Typst looks up local (non-@preview) packages.
    Mirrors Typst's own resolution: TYPST_PACKAGE_PATH if set,
    otherwise {data-dir}/typst/packages.
    SEE: https://github.com/typst/packages#local-packages

    The conda-forge typst package (installed by pixi) overrides
    TYPST_PACKAGE_PATH on activation to point inside the pixi environment,
    which other projects on this machine can't see. That override is ignored
    in favour of the user's own value (saved by conda in
    TYPST_PACKAGE_PATH_CONDA_BACKUP) or the OS default.
    """
    env = os.environ.get("TYPST_PACKAGE_PATH")
    conda_prefix = os.environ.get("CONDA_PREFIX")
    if env and conda_prefix:
        conda_pkg_path = Path(conda_prefix) / "share" / "typst" / "packages"
        if Path(env).resolve() == conda_pkg_path.resolve():
            env = os.environ.get("TYPST_PACKAGE_PATH_CONDA_BACKUP")

    if env:
        return Path(env)

    if sys.platform == "win32":
        data_dir = Path(os.environ["APPDATA"])
    elif sys.platform == "darwin":
        data_dir = Path.home() / "Library" / "Application Support"
    else:
        xdg = os.environ.get("XDG_DATA_HOME")
        data_dir = Path(xdg) if xdg else Path.home() / ".local" / "share"

    return data_dir / "typst" / "packages"


def local_install_dir() -> Path:
    return local_packages_dir() / LOCAL_NAMESPACE / PKG_NAME / VERSION

if __name__ == "__main__":
    raise SystemExit("This module is not meant to be run directly.")
