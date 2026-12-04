#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to the output dir.

The image itself is drawn by render.py (Pillow, no network) in this
same repository; main.py only places the finished PNG at
$MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Integrity check: the copy must be a whole PNG of the expected size.
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("ERROR: output is not a PNG", file=sys.stderr)
        sys.exit(1)
    size = os.path.getsize(dst)
    if size > 1048576:
        print(f"ERROR: output {size} bytes exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)
    print(f"copied {src} -> {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
