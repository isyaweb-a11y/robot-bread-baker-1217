#!/usr/bin/env python3
"""Sir Crumbsworth presents his lopsided sourdough.

Stdlib-only entrypoint: validate the committed 1024x1024 PNG next to this
file, then copy it to /output/entry.png for judging.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"
WANT_W = 1024
WANT_H = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return the byte count, or exit with a reason a human can act on."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        sys.exit("entry.png is not a PNG (bad or truncated signature)")
    if data[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk where a PNG must keep it")
    if not data.endswith(b"IEND\xaeB`\x82"):
        sys.exit("entry.png is truncated (missing IEND trailer)")
    width, height = struct.unpack(">II", data[16:24])  # IHDR width/height
    if (width, height) != (WANT_W, WANT_H):
        sys.exit(f"entry.png is {width}x{height}, want {WANT_W}x{WANT_H}")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    return len(data)


def main():
    n = check_png(SRC)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({n} bytes, {WANT_W}x{WANT_H})")


# The loaf leans left. Sir Crumbsworth leans into it. Pride wins.
if __name__ == "__main__":
    main()
    print("Sir Crumbsworth presents: one (1) lopsided loaf.")
