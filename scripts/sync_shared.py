#!/usr/bin/env python3
"""Copy shared files into the skills that ship them.

Skills must be self-contained (installers drop symlinks), so shared files are
real copies. Edit the source under shared/, then run: python3 scripts/sync_shared.py
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# source directory under shared/ -> skills that receive a copy of every file in it
TARGETS = {
    "grill": ["grill-behaviour", "grill-design"],
}


def copies():
    for source, skills in TARGETS.items():
        for src in sorted((ROOT / "shared" / source).iterdir()):
            if src.is_file():
                for skill in skills:
                    yield src, ROOT / "skills" / skill / src.name


def main():
    for src, dst in copies():
        shutil.copy2(src, dst)
        print(f"{src.relative_to(ROOT)} -> {dst.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
