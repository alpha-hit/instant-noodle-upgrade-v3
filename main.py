#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade - final-round entry.

The upgrade: halve the water. One block cooked in half a cup instead of
a full pot drinks the liquid down as it softens, so the broth thickens
into a glossy glaze that clings to every strand. Nothing is added, no
egg, no extra pan - the same pack, but the soup has become the sauce.

The program assembles the entry line from its named fragments, checks
the finished text against the brief's shape rules, prints it, and writes
the identical line to $MAKEFUN_OUTPUT_DIR/entry.txt (or beside this file
when run by hand), then reads it back to prove the write. Python 3.13,
standard library only, deterministic.
"""

import os
import sys
from pathlib import Path

# The three movements of the upgrade: the measurement change, what
# happens in the pot, and the payoff in the bowl.
MEASURE = "Crack the block into half a cup of water instead of a full pot"
METHOD = "as the noodles drink it down the broth thickens into a glossy glaze that clings to every strand"
PAYOFF = "the same pack, but the soup has become the sauce"

WORD_FLOOR, WORD_CEILING = 20, 45
CHAR_FLOOR, CHAR_CEILING = 100, 300


def compose(measure, method, payoff):
    """Stitch the three movements into one sentence."""
    return f"{measure}, and {method} - {payoff}."


ENTRY = compose(MEASURE, METHOD, PAYOFF)


def problems(line):
    """Collect every shape-rule violation in the finished line."""
    found = []
    words = line.split()
    if not WORD_FLOOR <= len(words) <= WORD_CEILING:
        found.append(f"{len(words)} words, want {WORD_FLOOR}-{WORD_CEILING}")
    if not CHAR_FLOOR <= len(line) <= CHAR_CEILING:
        found.append(f"{len(line)} chars, want {CHAR_FLOOR}-{CHAR_CEILING}")
    if line.count(".") != 1 or not line.endswith("."):
        found.append("must be exactly one sentence")
    if any(ch in line for ch in "!?;:"):
        found.append("no other sentence-ending mark allowed")
    if "\n" in line or "  " in line:
        found.append("must be a single line")
    # The twist is the water cut: the line must name it.
    for must in ("half a cup", "glaze", "sauce"):
        if must not in line:
            found.append(f"lost the twist: missing {must!r}")
    return found


def output_file():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(folder) if folder else Path(__file__).resolve().parent
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


def persist(line, path):
    """Write the line, read it back, and report whether it survived."""
    path.write_text(line + "\n", encoding="utf-8", newline="\n")
    return path.read_text(encoding="utf-8") == line + "\n"


def main():
    faults = problems(ENTRY)
    if faults:
        for fault in faults:
            print(f"entry rejected: {fault}", file=sys.stderr)
        return 1
    path = output_file()
    if not persist(ENTRY, path):
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    print(
        f"({len(ENTRY.split())} words, {len(ENTRY)} chars)",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
