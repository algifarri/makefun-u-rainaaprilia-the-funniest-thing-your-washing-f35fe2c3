#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in the washing machine's voice
to /output/entry.txt (UTF-8, 118 Unicode code points, inside the
1-280 gate). Deterministic, standard library only, no network,
no input.

The line itself: the machine as the clingy partner in the
relationship, not the owner. It is checked on every load as if it
might run away -- but it is bolted to the floor, and the owner is
the one who walks out after every cycle. The joke's turn is the
reversal at the end: the machine is not the flight risk, the human
is. "Bolted to the floor" is unmistakably a washing machine
(they vibrate and walk if they are not), the voice stays
smug-wounded from the first word to the last, and the angle is
not another sock-eating or lost-coin line.
"""

import os

LINE = (
    "You check on me every load like I'm going to run away. "
    "Sweetheart, I'm bolted to the floor. You're the one who leaves."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    # LINE is exactly 118 Unicode code points: inside the 1-280 gate.
    # No trailing newline is written: the file is byte for byte the line.
    # Fail loudly instead of shipping an invalid entry if it ever changes.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
