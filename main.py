#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = 'I heard the alarm; I just assumed it was applauding how well I was sleeping.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
