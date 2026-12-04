#!/usr/bin/env python3
"""Entry point for news-image-20261204.

Copies the pre-rendered front-page image (entry.png, drawn by render.py
in this same repository) to $MAKEFUN_OUTPUT_DIR/entry.png.

Standard library only; no network; deterministic — the same bytes are
written on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
