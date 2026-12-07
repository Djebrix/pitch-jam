# SPDX-License-Identifier: MIT
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch (Name, Hook, Core loop, Why replay)
to entry.txt inside $ENTRY_OUTPUT_DIR (default /output). Stdlib
only, no network, deterministic.
"""

import os

PITCH = """Name: GHOST SHIFT
Hook: You run the night shift at a convenience store where every customer is a ghost with unfinished business.
Core loop: In the first 30 seconds, read the ghost's cryptic clue, grab the right item off the shelves, and check them out before they lose patience and haunt the aisles.
Why replay: Every night deals a new roster of ghosts, clues and shelf layouts, and each ghost you satisfy, or fail, unlocks a different ending for the store, while the closing-time rush gets harder every night."""

assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
assert len(PITCH.split()) <= 120, "pitch must be at most 120 words"
assert PITCH.strip(), "pitch must not be only whitespace"
assert len(PITCH.splitlines()) == 4, "pitch must be exactly four lines"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
