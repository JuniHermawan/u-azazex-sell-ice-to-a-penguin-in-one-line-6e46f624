#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (make.fun).

Writes a single one-line sales pitch selling ice to a penguin to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local testing).

The pitch: an ice phone. Three concrete reasons a penguin would want it
(never needs charging, never drops a call, melts away from awkward
conversations), then a sharp turn and an explicit buy call. No snow, cold
or fish jokes -- the angles a hundred other lines will reach for.

The line is assembled from its documented parts (HOOK, REASONS, TURN)
and checked against the verbatim v1c final in EXPECTED, so any drift
in wording, punctuation or spacing fails loudly instead of silently
changing the entry.

Stdlib only, deterministic, no network.
"""

import os
import sys

# The entry, built from documented parts so each beat of the pitch is
# visible and independently checkable. The assembly must reproduce the
# v1c final line byte-for-byte (163 characters); the EXPECTED guard
# below enforces that.
HOOK = "Penguin, meet the only phone"
REASONS = [
    "that never needs charging",
    "never drops a call",
    "and melts quietly the moment a conversation gets awkward",
]
TURN = "\u2014 buy it before it ghosts you."

LINE = HOOK + " " + ", ".join(REASONS) + " " + TURN

# The v1c final line, kept verbatim as the ground truth for the guard.
EXPECTED = "Penguin, meet the only phone that never needs charging, never drops a call, and melts quietly the moment a conversation gets awkward \u2014 buy it before it ghosts you."


def main() -> int:
    # Gate: the assembled line must be exactly the v1c final, 1-199
    # characters, a single line, not blank.
    assert LINE == EXPECTED, "assembled line drifted from the v1c final"
    assert len(LINE) == 163, "line must be 163 characters"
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
