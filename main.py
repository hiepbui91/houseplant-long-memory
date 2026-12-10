"""The Houseplant's Long Memory.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to ./output/entry.txt when the variable is unset or blank.

The entry is one line, the note a neglected houseplant leaves for the
person who forgot to water it: polite on the surface, cutting
underneath, with one concrete detail of plant life. The gate requires
entry.txt to be UTF-8 text of 1 to 200 characters, not only white
space, with no trailing newline.
"""

import os
import sys

ENTRY = (
    "Please don't worry about me — my leaves have only drooped low "
    "enough to sip the dust off the windowsill, and honestly, the view "
    "down here is lovely."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry must be 1-200 characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not output_dir:
        output_dir = os.path.join(".", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
