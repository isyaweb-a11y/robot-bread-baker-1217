#!/usr/bin/env python3
"""Sir Crumbsworth presents his lopsided sourdough. Stdlib-only: validate the committed PNG, copy it out."""
import os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

def check_png(path):
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    w, h = struct.unpack(">II", data[16:24])   # IHDR width/height
    if (w, h) != (1024, 1024):
        sys.exit(f"entry.png is {w}x{h}, want 1024x1024")
    if len(data) > 1_048_576:
        sys.exit("entry.png over the 1 MiB gate")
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
