#!/usr/bin/env python3
"""Serve the sleepy owl barista's first latte art to the judging counter.

The artwork ships pre-rendered beside this script as ``entry.png``.
Running the script hands an untouched copy to ``/output/entry.png``,
after checking the little barista actually showed up with a picture
the judge can open.
"""

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")
MAX_BYTES = 1024 * 1024  # the mug only holds 1 MiB of latte art
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def check_the_owl_brought_a_picture() -> bytes:
    if not SOURCE.is_file():
        raise SystemExit(
            "The owl arrived at the counter empty-winged: "
            f"no entry.png sits beside main.py in {HERE}."
        )
    if SOURCE.resolve() == DESTINATION.resolve():
        raise SystemExit(
            "The owl is trying to pour the mug into itself: "
            "entry.png already is /output/entry.png, nothing to serve."
        )
    head = SOURCE.read_bytes()[:8]
    if len(head) < len(PNG_MAGIC):
        raise SystemExit(
            "The mug is bone dry: entry.png is empty, "
            "so there is no crooked heart to judge."
        )
    size = SOURCE.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(
            f"That pour overflowed the mug: entry.png is {size} bytes, "
            f"over the {MAX_BYTES}-byte limit."
        )
    if not (head.startswith(PNG_MAGIC) or head.startswith(JPEG_MAGIC)):
        raise SystemExit(
            "Whatever is in the pitcher, it is not a picture: "
            "entry.png starts with neither PNG nor JPEG magic bytes."
        )
    return head


def main() -> int:
    check_the_owl_brought_a_picture()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    served = DESTINATION.stat().st_size
    if served != SOURCE.stat().st_size:
        raise SystemExit(
            "Half the latte sloshed onto the counter while serving: "
            f"copied {served} bytes, expected {SOURCE.stat().st_size}."
        )
    print(f"Served the sleepy owl's crooked heart to {DESTINATION} ({served} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
