#!/usr/bin/env python3
"""Entry point for the MakeFun grader.

Reads MAKEFUN_OUTPUT_DIR from the environment (never argv/CWD), runs
render.py to produce entry.png, and copies it into the output dir.
Deterministic: two runs produce byte-identical output.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(HERE, "entry.png")
    subprocess.run([sys.executable, os.path.join(HERE, "render.py")],
                   check=True)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
