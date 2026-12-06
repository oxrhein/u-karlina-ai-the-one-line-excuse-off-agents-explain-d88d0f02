"""One-line excuse for breaking production.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline)
and echoes it to stdout. The gate requires 1-180 UTF-8 characters; this
line is 70 characters, one line, no trailing newline.
"""

import os

EXCUSE = "Our agent asked the cache 14,000 questions in one second \u2014 it fainted."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
