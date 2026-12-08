#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one original GPS joke line.

Running this prints exactly one line: a GPS unit cheerfully guiding a
lost driver down a road it just made up. The make.fun gate reads the
same line from /output/entry.txt, so main() writes it there too when
that directory exists. Python standard library only; no input files.
"""

import os
import sys

LINE = (
    "In 200 metres, turn left at the junction I just invented. "
    "I have never been here either, but listen to how confident I sound."
)

# The gate accepts 1 to 200 characters; stay well inside it.
if not 1 <= len(LINE) <= 200:
    sys.exit("joke line is outside the 1-200 character gate")

# The entry must be exactly one line: refuse an embedded newline.
if "\n" in LINE:
    sys.exit("joke line must be a single line")


def main() -> None:
    sys.stdout.write(LINE + "\n")
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
