#!/usr/bin/env python3
"""Pitch a Game in One Line -- entry program.

Writes one line pitching an original game idea to a publisher, capped
at 140 characters, to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with no network,
an empty writable /output, and MAKEFUN_OUTPUT_DIR set to /output.
The program is deterministic: the same fixed line every run.
"""

import os
import sys

# The pitch: UNDO. Every death rewinds the game -- and your real life,
# one day per death. Three beats: the death, the rewind spilling into
# real life, the cost landing on one specific person -- your own mother
# no longer knows your name. It names the game, shows the hook in one
# concrete rule, and ends on a four-word punch.
LINE = (
    "UNDO: every death rewinds the game \u2014 and your real life, "
    "one day per death. Die ten times and your own mother "
    "won\u2019t know your name."
)

MAX_CHARS = 140


def check_line(line):
    """Gate the line the same way the sealed scorer does: UTF-8 text,
    1 to 140 characters, not only white space."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d cap"
            % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
