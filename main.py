#!/usr/bin/env python3
"""News Image 3 December 2026 — entry program (STDLIB ONLY).

The poster is pre-rendered by generate.py (Pillow, local only) and shipped
in this repo as entry.png. This program just verifies that file and copies
it to the output directory, using nothing but the standard library, so it
runs on the grading server exactly as it runs locally.
"""
import hashlib
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(msg):
    print("main.py: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(outdir, "entry.png")

    try:
        with open(src, "rb") as fh:
            head = fh.read(33)
    except OSError as exc:
        fail("cannot read entry.png: %s" % exc)

    if head[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG (bad magic bytes)")
    if head[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM or width < 1 or height < 1:
        fail("entry.png is %dx%d (max %dx%d)" % (width, height, MAX_DIM, MAX_DIM))

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        fail("entry.png is %d bytes (max %d)" % (size, MAX_BYTES))

    digest = hashlib.sha256()
    with open(src, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)

    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(src, dst)
    print("main.py: copied entry.png (%d bytes, %dx%d, sha256 %s) to %s"
          % (size, width, height, digest.hexdigest(), dst))


if __name__ == "__main__":
    main()
