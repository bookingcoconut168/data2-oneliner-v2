#!/usr/bin/env python3
"""Write the one-liner explanation to /output/entry.txt."""

import os

LINE = "I renamed every variable to data2 because now the error message just says data2 is undefined, which narrows the bug down to all of them at once."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
