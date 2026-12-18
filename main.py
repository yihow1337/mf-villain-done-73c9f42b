#!/usr/bin/env python3
"""Write the monologue to entry.txt in the output directory.

The text lives in entry.txt beside this script; the same bytes are emitted on
every run. The gate wants UTF-8 text of 1 to 500 characters, not blank.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"


def main():
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip() or not 1 <= len(text) <= 500:
        raise SystemExit("entry.txt is blank or outside the 1-500 character gate")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_bytes(text.encode("utf-8"))

    print("wrote %s (%d chars)" % (dest, len(text)), file=sys.stderr)


if __name__ == "__main__":
    main()
