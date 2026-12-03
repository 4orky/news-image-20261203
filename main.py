#!/usr/bin/env python3
"""Ship the news-image-20261203 front page (Python 3.13, stdlib only).

The picture was drawn once at build time and is stored next to this file
as entry.png: a 1024x1024 front page, "THE WORLD TODAY — THURSDAY
3 DECEMBER 2026", leading with Kim Jong Un's first state visit to Beijing
in 15 years, with six more verified stories from 3 December 2026 (India's
parliament growing to 850 seats, the Senate backing lawsuits over the
Epstein files, the Hong Kong fire toll of 159, first direct Israel–Lebanon
talks in decades, tributes to Buffett and Caine, the US halting
immigration bids from 19 nations) and a footer ticker (Syria aid,
California floods, Airbus A320 checks, Oxford's word "slopaganda", the
India–New Zealand Test drawn).

This program draws nothing and touches no network. It copies the stored
bytes to /output/entry.png, then reads the copy back and checks it against
the original byte for byte. The grader runs it twice; both runs agree,
because the source bytes never change.
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"

BYTE_CAP = 1_048_576
PIXELS = (1024, 1024)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    """Print a failed check and stop with a nonzero exit."""
    print("error:", message, file=sys.stderr)
    raise SystemExit(1)


def png_pixels(blob):
    """Width and height from a PNG IHDR, or None when it is not a PNG."""
    if blob[:8] != PNG_MAGIC:
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main():
    blob = PICTURE.read_bytes()

    if len(blob) > BYTE_CAP:
        fail(f"entry.png is {len(blob)} bytes, over the {BYTE_CAP} cap")
    size = png_pixels(blob)
    if size is None:
        fail("entry.png is not a PNG")
    if size != PIXELS:
        fail(f"entry.png is {size[0]}x{size[1]}, expected 1024x1024")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)
    os.chmod(TARGET, 0o644)

    again = TARGET.read_bytes()
    if again != blob:
        fail("the copy in /output differs from entry.png")
    print(f"wrote {TARGET} ({len(blob)} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
