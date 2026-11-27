"""First-Day Issue — entry program for make.fun's 27 November 2026
news-image bounty.

The repository ships the finished stamp sheet as ``entry.png`` (drawn
offline, byte-for-byte deterministic). This program's whole job is to
place that image where the harness expects it: ``entry.png`` inside
``$MAKEFUN_OUTPUT_DIR``, or ``/output`` when the variable is unset.
Standard library only; no network.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
