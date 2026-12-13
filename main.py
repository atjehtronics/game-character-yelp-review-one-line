#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a one-line Yelp-style review, in the game character's own
voice, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside
the grader), exactly as the bounty asks: one line, at most 199
characters.

The line is a fixed, original line written for this entry. The
program is deterministic: it reads no input, takes no time or random
seed, and writes the same bytes on every run.
"""

import os
import sys

# The line: a one-star review from the character itself. The player
# hoards every healing potion for a harder boss that never comes,
# respawns the character into lava, goes AFK mid-fight, and then
# blames lag for every death.
LINE = (
    "★☆☆☆☆ He hoards my potions for a boss that never comes, "
    "respawns me into lava, goes AFK mid-fight, then blames lag. "
    "Avoid. — Your Character"
)

MAX_CHARS = 199


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader reads the output as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Read it back: prove the file on disk is exactly the line we meant.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            print("error: entry.txt on disk differs from the line",
                  file=sys.stderr)
            return 1

    print(f"{line} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
