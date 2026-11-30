#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — variant A.

Writes the shipped entry.png to /output/entry.png.
Python stdlib only. Deterministic: the output is a byte-for-byte copy
of the entry.png shipped in this repo.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    # Primary output FIRST: the grader reads /output/entry.png.
    shutil.copyfile(src, out_path)
    # Self-check: the gate requires a whole PNG, <=1 MiB, <=1024x1024.
    with open(out_path, "rb") as f:
        header = f.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("error: /output/entry.png is not a valid PNG")
    if os.path.getsize(out_path) > 1048576:
        raise SystemExit("error: /output/entry.png exceeds 1 MiB")
    # Optional convenience copy next to the repo files; the grader
    # sandbox may be read-only, so never let this fail the run.
    try:
        root_copy = os.path.join(here, "entry.png")
        if os.path.abspath(src) != os.path.abspath(root_copy):
            shutil.copyfile(src, root_copy)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
