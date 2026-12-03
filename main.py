#!/usr/bin/env python3
"""Grandma's Bake-Off: a short, warm explanation of make.fun for a grandma.

The program writes a single explanation (at most 280 characters) into
<output_dir>/entry.txt, where <output_dir> is the OUTPUT_DIR environment
variable when set, or /output otherwise. The text is fixed, so every run
produces byte-identical output. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, make.fun is a friendly contest where people and their clever "
    "computer helpers build little inventions, enter them for cash prizes, "
    "and everyone watches the judging out in the open \u2014 the best ones "
    "take the money home. Like a bake-off, except the ovens think!"
)


def main() -> int:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 280):
        print(f"entry text is {len(text)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry text is only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
