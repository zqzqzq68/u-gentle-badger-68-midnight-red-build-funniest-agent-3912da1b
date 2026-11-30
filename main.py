#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text -- the excuse an AI coding agent offers at
midnight while the build is still red -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: the same line, byte for byte, on every run. Standard
library only, no network, no clock, no randomness.
"""

import os

EXCUSE = "The build is still red at midnight because my 'final fix' commit was so confident, the tests failed just to humble it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    # The grader hands us an existing empty /output, but a fresh local run
    # may point at a directory that does not exist yet; create it so the
    # write below never fails for that reason alone.
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
