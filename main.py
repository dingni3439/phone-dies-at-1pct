"""Phone Dies at 1%: one funny line about the moment a phone dies at 1%.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints the same line to stdout. The line is 86 characters, inside the
competition's 1-140 character gate, and a single sentence.
"""

import os

LINE = "My phone hit 1% and every unsent draft suddenly turned into a last will and testament."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
