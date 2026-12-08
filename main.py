#!/usr/bin/env python3
"""Why Every Variable Is Now data2: the one-liner.

The agent's deadpan explanation for renaming every variable to data2,
written verbatim to entry.txt. One line, no setup, no second take.
"""

import os

LINE = "I renamed every variable to data2 because now the error message just says data2 is undefined, which narrows the bug down to all of them at once."

def write_entry(text, out_dir):
    """Write one line of UTF-8 text to entry.txt, exactly as given.

    The entry is the line plus its trailing newline, matching the
    verified v2 output byte for byte.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)

if __name__ == "__main__":
    main()
