#!/usr/bin/env python3
"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes the original 1024x1024 picture shipped in this repository
(entry.png) to /output/entry.png, as the make.fun bounty requires.
The picture: a snowman in a vendor apron, bow tie and paper hat,
giving a brave thumbs-up behind his ice-cream cart while melt drips,
a sagging base and a spreading puddle give him away; a seagull in
sunglasses and a crab with an ice pack watch in alarm.

Standard library only, no network. The output directory can be
overridden with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(path: str) -> None:
    size = os.path.getsize(path)
    if not 0 < size <= MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, outside 1..{MAX_BYTES}")
    with open(path, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    validate(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    if os.path.abspath(destination) != os.path.abspath(source):
        shutil.copyfile(source, destination)
    validate(destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes, 1024x1024)")


if __name__ == "__main__":
    sys.exit(main())
