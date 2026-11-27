"""One Line to Your Younger Self — make.fun entry.

Writes the single entry line to the output directory.
"""

import os

ENTRY = "The night Dad pulls over in the rain to teach you the spare tire, listen \u2014 it's the last thing he'll ever teach you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The entry is exactly one line, written verbatim, no trailing newline:
    # the gate counts characters, so the file holds the line and nothing else.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
