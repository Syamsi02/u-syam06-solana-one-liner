"""Solana one-liner entry: writes the pitch to the output file."""

import os
import sys

LINE = "On Solana, sending money across the world costs less than the text telling your friend you sent it."


def main() -> int:
    # The gate counts every character, so the file holds exactly the line.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
