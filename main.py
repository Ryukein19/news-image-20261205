#!/usr/bin/env python3
"""Entry point for the MakeFun grader.

Reads MAKEFUN_OUTPUT_DIR from the environment (never argv/CWD) and
copies the already-committed entry.png into the output dir.
No rendering happens here: the committed image is the approved final
image, so it is copied as-is. Deterministic: two runs produce
byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(HERE, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
