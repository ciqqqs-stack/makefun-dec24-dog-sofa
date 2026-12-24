#!/usr/bin/env python3
"""Copy the bundled entry image to the make.fun output directory.

The image is a golden retriever sitting primly amid exploded sofa
cushion fluff, feathers on its head and nose, paw prints in the fluff,
wearing a transparently innocent side-eye. Validates the PNG header,
dimensions (1024x1024) and size (<= 1 MiB) before copying, using only
the standard library.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
EXPECTED = (1024, 1024)


def png_dimensions(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    dims = png_dimensions(data)
    if dims != EXPECTED:
        raise ValueError(f"entry.png is {dims[0]}x{dims[1]}, expected 1024x1024")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    if dest.stat().st_size != len(data):
        raise IOError("copied entry.png size does not match the source")
    print(f"wrote {dest} ({len(data)} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
