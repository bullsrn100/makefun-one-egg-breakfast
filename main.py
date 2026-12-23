#!/usr/bin/env python3
"""Write the one-line egg breakfast entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Fry the egg onto a lacy Parmesan crisp: crackling salty edges, "
    "molten yolk, tender white - one pan, two minutes, and a plain egg "
    "tastes like the best part of a grilled cheese."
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
    # Read back so a short or altered write fails loudly instead of silently.
    assert target.read_bytes() == payload


if __name__ == "__main__":
    main()
