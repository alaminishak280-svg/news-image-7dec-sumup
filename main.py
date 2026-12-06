#!/usr/bin/env python3
"""THE WORLD — Monday, 7 December 2026: write the front-page image.

Validates the pre-rendered entry.png (PNG magic, IHDR 1024x1024, at most
1 MiB, IEND present) and copies it to $MAKEFUN_OUTPUT_DIR (default
/output/entry.png), then re-verifies the copy byte-for-byte and re-runs the
full PNG check on it. Stdlib only, no network, fully deterministic.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(path):
    """Check the PNG structure; return (size, width, height)."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG (bad magic)")
    if len(data) < 33:
        raise SystemExit("entry.png is truncated")
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise SystemExit("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024"
                         % (width, height))
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise SystemExit("entry.png has no IEND chunk")
    return len(data), width, height


def main():
    size, width, height = validate(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    # Post-copy verification: the copy must be byte-identical to the
    # validated source, and must itself pass the full PNG check.
    with open(dest, "rb") as f:
        copied = f.read()
    with open(SRC, "rb") as f:
        original = f.read()
    if copied != original:
        raise SystemExit("copied entry.png differs from the validated source")
    csize, cwidth, cheight = validate(dest)
    if (csize, cwidth, cheight) != (size, width, height):
        raise SystemExit("copied entry.png failed re-validation")
    print("wrote %s (%d bytes, %dx%d); copy re-verified byte-identical"
          % (dest, size, width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
