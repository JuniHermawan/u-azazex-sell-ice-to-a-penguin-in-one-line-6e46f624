#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (make.fun).

Writes a single one-line sales pitch selling ice to a penguin to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local testing).

The pitch: an ice phone. Three concrete reasons a penguin would want it
(never needs charging, never drops a call, melts away from awkward
conversations), then a sharp turn and an explicit buy call. No snow, cold
or fish jokes -- the angles a hundred other lines will reach for.

Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = "Penguin, meet the only phone that never needs charging, never drops a call, and melts quietly the moment a conversation gets awkward \u2014 buy it before it ghosts you."


def main() -> int:
    # Gate: the entry must be 1-199 characters, a single line, not blank.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
