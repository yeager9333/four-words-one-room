#!/usr/bin/env python3
"""Four Words, One Room — the line said out loud.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no file reads, no arguments:
the line lives in this file and nowhere else.
"""

import os
import sys

# The line, exactly as spoken: quoted speech, one line, under 140 chars.
SPOKEN_LINE = '"Relax \u2014 I already told them it was your idea."'

CHAR_LIMIT = 140


def fail(message):
    """Print an error and return a nonzero exit code."""
    print("error: " + message, file=sys.stderr)
    return 1


def entry_path():
    """Resolve the output file from the environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return None
    return os.path.join(out_dir, "entry.txt")


def main():
    if len(SPOKEN_LINE) > CHAR_LIMIT:
        return fail(
            "entry line is %d characters, over the %d limit"
            % (len(SPOKEN_LINE), CHAR_LIMIT)
        )
    target = entry_path()
    if target is None:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SPOKEN_LINE + "\n")
    # Read it back: the file must hold exactly the line, nothing else.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != SPOKEN_LINE + "\n":
        return fail("entry.txt does not hold exactly the spoken line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
