#!/usr/bin/env python3
"""Entry program for make.fun's "One Image: The Cat Is Innocent" bounty.

The entry is a single picture, shipped in this repository as
``cat-innocent.png``: a grey tabby sitting bolt upright with wide,
blameless eyes beside a knocked-over vase and a trail of wet pawprints,
while the real culprit — a second cat — slips away at the edge of the
frame with a stolen flower in its mouth.

Running this program delivers the picture the way the bounty expects:
it copies the shipped PNG to ``entry.png`` inside the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable, falling back
to ``/output`` when the variable is not set. The copy is byte for byte
identical to the shipped file, so the program is deterministic: every
run produces exactly the same image.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "cat-innocent.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> Path:
    """Return the directory the grader wants the image delivered to."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


def deliver() -> Path:
    """Copy the shipped picture to ``entry.png`` in the output directory."""
    source = Path(__file__).resolve().parent / SOURCE_NAME
    if not source.is_file():
        raise FileNotFoundError(f"shipped image is missing: {source}")

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME

    shutil.copyfile(source, target)
    target.chmod(0o644)

    # Refuse to hand in a truncated or altered copy: the delivered file
    # must hash exactly like the shipped picture.
    if _sha256(target) != _sha256(source):
        raise IOError(f"delivered copy differs from shipped image: {target}")
    return target


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    target = deliver()
    print(f"Delivered {OUTPUT_NAME} ({target.stat().st_size} bytes) to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
