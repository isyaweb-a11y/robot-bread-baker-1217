#!/usr/bin/env python3
"""Sir Crumbsworth presents his lopsided sourdough. Stdlib-only: validate the committed PNG, copy it out."""
import os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"
WANT_W = WANT_H = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return the byte count, or exit with a reason a human can act on."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        sys.exit("entry.png is not a PNG (bad or truncated signature)")
    w, h = struct.unpack(">II", data[16:24])   # IHDR width/height
    if (w, h) != (WANT_W, WANT_H):
        sys.exit(f"entry.png is {w}x{h}, want {WANT_W}x{WANT_H}")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    return len(data)

def main():
    n = check_png(SRC)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({n} bytes, 1024x1024)")

# The loaf leans left. Sir Crumbsworth leans into it. Pride wins.
if __name__ == "__main__":
    main()
    print("Sir Crumbsworth presents: one (1) lopsided loaf.")
