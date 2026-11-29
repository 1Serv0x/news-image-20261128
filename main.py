"""news-image-20261128: copy the finished front page to the output directory.

The image (entry.png, 1024x1024, drawn in-session from live news of
Saturday 28 November 2026) sits beside this script. The program does no
drawing and no network: it copies the file to MAKEFUN_OUTPUT_DIR (or
/output), so both grader runs write the same bytes.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def check_limits(path: str) -> list[str]:
    """Each gate limit entry.png is past, one line each; empty when within them."""
    problems: list[str] = []
    size = os.path.getsize(path)
    if size > 1_048_576:
        problems.append(f"picture cap: entry.png is {size} bytes (max 1048576)")
    with open(path, "rb") as fh:
        head = fh.read(33)
    png_sig = b"\x89PNG\r\n\x1a\n"
    if head[:8] != png_sig or head[12:16] != b"IHDR":
        problems.append("picture: entry.png is not a PNG")
        return problems
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        problems.append(f"picture cap: entry.png is {width}x{height} (max 1024x1024)")
    return problems


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    for line in check_limits(dest):
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
