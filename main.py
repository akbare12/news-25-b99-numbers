#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only: os and shutil. The image is rendered at build time by
gen.py (PIL) and committed as entry.png; this program only copies it,
so it runs identically in the stdlib-only grader sandbox.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # The committed image is already gate-sized; refuse a bad build early.
    assert os.path.getsize(SRC) < 1048576, "entry.png over 1 MiB"
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
