# SPDX-License-Identifier: MIT
"""Entry program for make.fun news-image-20261128.

Copies the rendered front-page image (entry.png, held in this
repository) to the output directory as entry.png. Standard library
only, no network, deterministic: every run writes the same bytes.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    payload = source.read_bytes()
    if not payload.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(payload)
    if target.stat().st_size != len(payload):
        raise IOError("written entry.png does not match the source bytes")


if __name__ == "__main__":
    main()
