#!/usr/bin/env python3
"""Write the one-line egg breakfast entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Slide the egg onto hot buttered toast with a swipe of chili crisp "
    "and a squeeze of lime: rich yolk, crunchy edges, bright heat - "
    "one egg, suddenly brunch."
)


def main() -> None:
    # Gate self-check: one plain-text line, under 180 characters.
    assert 1 <= len(ENTRY) < 180
    assert "\n" not in ENTRY and "#" not in ENTRY and "http" not in ENTRY
    payload = (ENTRY + "\n").encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(payload)
    target.chmod(0o644)
    assert target.read_bytes() == payload


if __name__ == "__main__":
    main()
