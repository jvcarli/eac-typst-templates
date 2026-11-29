#!/usr/bin/env python3

"""
Installs the package into the Typst local packages directory so other
projects can locally import it with:

    #import "@local/eac-typst-templates:<version>"

The target is {data-dir}/typst/packages/local/<name>/<version>/
(or $TYPST_PACKAGE_PATH/local/<name>/<version>/ when that variable is set).
Respects .typstignore. The name and version are read from typst.toml.

Usage:
    python scripts/install_pkg.py              # install (overwrites same version)
    python scripts/install_pkg.py --uninstall  # remove the installed version
"""

import argparse
import os
import shutil
import sys
from build_pkg import copy_package
from get_pkg_env import REPO_ROOT, PKG_NAME, VERSION, LOCAL_NAMESPACE, local_install_dir


def install():
    target = local_install_dir()

    print(f"Installing {PKG_NAME} {VERSION}")
    print(f"  {REPO_ROOT}")
    print(f"  -> {target}")

    count = copy_package(target)

    print(f"Done. ({count} files)")
    print(f'Import with: #import "@{LOCAL_NAMESPACE}/{PKG_NAME}:{VERSION}"')


def uninstall():
    target = local_install_dir()

    print(f"Uninstalling {PKG_NAME} {VERSION}")
    print(f"  {target}")

    if target.is_junction():
        os.rmdir(target)
    elif target.is_symlink():
        target.unlink()
    elif target.exists():
        shutil.rmtree(target)
    else:
        print("Not installed, nothing to do.")
        return

    # Clean up the now empty <name>/ directory, leaving other versions alone.
    pkg_dir = target.parent
    if pkg_dir.exists() and not any(pkg_dir.iterdir()):
        pkg_dir.rmdir()

    print("Done.")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0].strip())
    parser.add_argument(
        "--uninstall", action="store_true", help="remove the installed version"
    )
    args = parser.parse_args()
    uninstall() if args.uninstall else install()


if __name__ == "__main__":
    sys.exit(main())
