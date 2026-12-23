"""One line from your suitcase after the trip.

Writes the suitcase's single deadpan line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output), UTF-8, one line.
"""

import os

LINE = "Seven outfits for three days, you sat on me to close me, and I've sat unopened by the door for a week."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
