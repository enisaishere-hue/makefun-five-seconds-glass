#!/usr/bin/env python3
"""Five Seconds to Explain the Glass -- make.fun entry.

Explain a drinking glass in five seconds, one sentence: what goes in,
what stays out, and why it costs forty dollars anyway.

Five seconds is the whole brief: one sentence, no setup, no second pour.

The program writes that one sentence to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). A command-line
argument may name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

EXPLANATION = (
    "It's a cup: water goes in, dignity stays out, "
    "and somehow it still costs forty dollars."
)


def main(argv):
    # Gate for this bounty: 1-200 characters of UTF-8 text.
    if not 1 <= len(EXPLANATION) <= 200:
        print("explanation must be 1-200 characters, got %d"
              % len(EXPLANATION), file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(EXPLANATION + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
